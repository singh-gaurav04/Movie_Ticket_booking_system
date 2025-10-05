from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import Movie, Show, Booking


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password_confirm', 'first_name', 'last_name')

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Password doesn't match")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError('Invalid credentials')
            if not user.is_active:
                raise serializers.ValidationError('User account is disabled')
            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('Must include username and password')


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class ShowSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only=True)
    movie_id = serializers.IntegerField(write_only=True)
    available_seats = serializers.SerializerMethodField()

    class Meta:
        model = Show
        fields = '__all__'

    def get_available_seats(self, obj):
        booked_seats = obj.bookings.filter(status='booked').count()
        return obj.total_seats - booked_seats


class BookingSerializer(serializers.ModelSerializer):
    show = ShowSerializer(read_only=True)
    show_id = serializers.IntegerField(write_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ('user', 'created_at', 'updated_at')

    def validate_seat_number(self, value):
        if value <= 0:
            raise serializers.ValidationError("Seat number must be positive")
        return value

    def validate(self, attrs):
        show_id = attrs.get('show_id')
        seat_number = attrs.get('seat_number')

        try:
            show = Show.objects.get(id=show_id)
        except Show.DoesNotExist:
            raise serializers.ValidationError("Show does not exist")

        if seat_number > show.total_seats:
            raise serializers.ValidationError(f"Seat number cannot exceed {show.total_seats}")

        # Check if seat is already booked
        existing_booking = Booking.objects.filter(
            show=show,
            seat_number=seat_number,
            status='booked'
        ).exists()

        if existing_booking:
            raise serializers.ValidationError("Seat is already booked")

        return attrs


class BookingCancelSerializer(serializers.Serializer):
    booking_id = serializers.IntegerField()

    def validate_booking_id(self, value):
        try:
            booking = Booking.objects.get(id=value)
            if booking.status == 'cancelled':
                raise serializers.ValidationError("Booking is already cancelled")
            return value
        except Booking.DoesNotExist:
            raise serializers.ValidationError("Booking does not exist")
