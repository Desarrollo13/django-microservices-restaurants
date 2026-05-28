from rest_framework import generics
from django.contrib.auth.models import User
from .serializers import RegisterSerializer,UserSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class MeView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserSerializer(request.user)

        return Response(serializer.data)


class UserDetailView(APIView):

    def get(self, request, user_id):

        try:

            user = User.objects.get(id=user_id)

            data = {
                'id': user.id,
                'username': user.username,
                'email': user.email,
            }

            return Response(data)

        except User.DoesNotExist:

            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )