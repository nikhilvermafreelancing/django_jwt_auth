from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import GenericViewSet
import accounts.models as accounts_models
from rest_framework import status
from rest_framework.response import Response
# Create your views here.


class UserView(GenericViewSet):
    permission_classes = (IsAuthenticated,)

    def get_user_list(self, request, *args, **kwargs):
        user_list = list(accounts_models.CustomUser.objects.filter(
            is_active=True).values('email'))
        return Response(data=user_list, status=status.HTTP_200_OK)

