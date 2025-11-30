from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg
from rest_framework.permissions import AllowAny
from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [AllowAny] 

    def get_queryset(self):
        queryset = Movie.objects.all()
        query = self.request.query_params.get('q')
        if query:
            queryset = queryset.filter(title__icontains=query)
        return queryset

    @action(detail=True, methods=['get', 'post'])
    def reviews(self, request, pk=None):
        movie = self.get_object()
        if request.method == 'POST':
            serializer = ReviewSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(movie=movie)
                return Response(serializer.data, status=201)
            return Response(serializer.errors, status=400)
        reviews = movie.reviews.all()
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def rating(self, request, pk=None):
        movie = self.get_object()
        avg_rating = movie.reviews.aggregate(Avg('rating'))['rating__avg']
        return Response({'average_rating': round(avg_rating, 2) if avg_rating else 0})
