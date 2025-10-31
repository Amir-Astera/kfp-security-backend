from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from apps.visits.models import Visit
from .serializers import (
    VisitReadSerializer, EntryRequestSerializer, ExitRequestSerializer
)
from apps.visits import services, selectors

class VisitViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = (Visit.objects
                .select_related('branch','checkpoint','purpose','agency')
                .all().order_by('-entry_time'))
    serializer_class = VisitReadSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['branch', 'checkpoint', 'purpose', 'is_vehicle']

    @action(detail=False, methods=['get'])
    def active(self, request):
        q = request.query_params.get('q', '').strip()
        qs = selectors.search_active(q) if q else selectors.active_visits_qs()
        page = self.paginate_queryset(qs)
        ser = self.get_serializer(page or qs, many=True)
        if page is not None:
            return self.get_paginated_response(ser.data)
        return Response(ser.data)

    @action(detail=False, methods=['post'])
    def entry(self, request):
        ser = EntryRequestSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        visit = services.register_entry(services.EntryData(**ser.validated_data))
        out = VisitReadSerializer(visit).data
        return Response(out, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'])
    def exit(self, request):
        ser = ExitRequestSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        visit = services.register_exit(ser.validated_data['visit_id'])
        out = VisitReadSerializer(visit).data
        return Response(out, status=status.HTTP_200_OK)
