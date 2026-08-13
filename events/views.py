from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('date')
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def register(self, request, pk=None):
        event = self.get_object()

        if event.capacity and event.seats_left is not None and event.seats_left <= 0:
            return Response({'error': 'Event is full'}, status=status.HTTP_400_BAD_REQUEST)

        registration, created = Registration.objects.get_or_create(
            event=event, user=request.user,
            defaults={'status': 'confirmed'}
        )
        if not created:
            if registration.status == 'cancelled':
                registration.status = 'confirmed'
                registration.save()
            else:
                return Response({'error': 'Already registered'}, status=status.HTTP_400_BAD_REQUEST)

        return Response(RegistrationSerializer(registration).data, status=status.HTTP_201_CREATED)

class RegistrationViewSet(viewsets.ModelViewSet):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        registration = get_object_or_404(Registration, pk=pk, user=request.user)
        registration.status = 'cancelled'
        registration.save()
        return Response(RegistrationSerializer(registration).data)