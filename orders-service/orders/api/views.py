import requests

from rest_framework import generics
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.response import Response

from orders.models import Order

from .serializers import OrderSerializer

from orders.authentication import get_user_from_token


class OrderCreateView(generics.ListCreateAPIView):

    serializer_class = OrderSerializer

    def get_queryset(self):

        payload = get_user_from_token(self.request)

        if not payload:
            raise AuthenticationFailed('Invalid token')

        return Order.objects.filter(
            user_id=payload['user_id']
        )

    def list(self, request, *args, **kwargs):

        payload = get_user_from_token(request)

        if not payload:
            raise AuthenticationFailed('Invalid token')

        orders = Order.objects.filter(
            user_id=payload['user_id']
        )

        data = []

        for order in orders:

            response = requests.get(
                f'http://host.docker.internal:8000/api/user/{order.user_id}/'
            )

            user_data = response.json()

            data.append({

                'id': order.id,

                'product_name': order.product_name,

                'quantity': order.quantity,

                'created_at': order.created_at,

                'user': user_data
            })

        return Response(data)

    def perform_create(self, serializer):

        payload = get_user_from_token(self.request)

        if not payload:
            raise AuthenticationFailed('Invalid token')

        serializer.save(
            user_id=payload['user_id']
        )