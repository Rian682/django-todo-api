from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import TodoSerializer
from .models import Todo

# Create your views here.

@api_view(['POST', 'GET'])
@permission_classes([IsAuthenticated])
def list_create_todo(request):
    if request.method == 'GET':
        todos = Todo.objects.filter(user=request.user)
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def todos_by_id(request, id):

    todos = get_object_or_404(Todo, id=id, user=request.user)

    if request.method == 'GET':
        serializer = TodoSerializer(todos)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = TodoSerializer(todos, data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        todos.delete()
        return Response(status=status.HTTP_200_OK)





