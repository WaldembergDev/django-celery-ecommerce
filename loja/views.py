from django.shortcuts import render
from .models import Pedido
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone

# Create your views here.