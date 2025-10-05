from rest_framework import status, generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from django.db import transaction
from .models import Movie, Show, Booking
from .serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    MovieSerializer,
    ShowSerializer,
    BookingSerializer,
    BookingCancelSerializer
)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def signup(request):
    """User registration endpoint"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'User created successfully',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            },
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login(request):
    """User login endpoint"""
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'Login successful',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            },
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MovieListView(generics.ListAPIView):
    """List all movies"""
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    # permission_classes = [permissions.IsAuthenticated]


class ShowListView(generics.ListAPIView):
    """List all shows for a specific movie"""
    serializer_class = ShowSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        movie_id = self.kwargs['movie_id']
        return Show.objects.filter(movie_id=movie_id)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def book_seat(request, show_id):
    """Book a seat for a specific show"""
    try:
        show = Show.objects.get(id=show_id)
    except Show.DoesNotExist:
        return Response({'error': 'Show not found'}, status=status.HTTP_404_NOT_FOUND)

    serializer = BookingSerializer(data=request.data)
    if serializer.is_valid():
        with transaction.atomic():
            # Check if show has available seats
            booked_seats = show.bookings.filter(status='booked').count()
            if booked_seats >= show.total_seats:
                return Response(
                    {'error': 'No seats available for this show'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Create booking
            booking = serializer.save(user=request.user, show=show)
            return Response({
                'message': 'Seat booked successfully',
                'booking': BookingSerializer(booking).data
            }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def my_bookings(request):
    """Get all bookings for the current user"""
    bookings = Booking.objects.filter(user=request.user)
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def cancel_booking(request, booking_id):
    """Cancel a specific booking"""
    try:
        booking = Booking.objects.get(id=booking_id, user=request.user)
    except Booking.DoesNotExist:
        return Response({'error': 'Booking not found'}, status=status.HTTP_404_NOT_FOUND)

    if booking.status == 'cancelled':
        return Response({'error': 'Booking is already cancelled'}, status=status.HTTP_400_BAD_REQUEST)

    booking.status = 'cancelled'
    booking.save()

    return Response({
        'message': 'Booking cancelled successfully',
        'booking': BookingSerializer(booking).data
    }, status=status.HTTP_200_OK)
