from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from apps.org.models import Branch, Checkpoint, Agency
from rest_framework import serializers

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['id','title','is_active']

class CheckpointSerializer(serializers.ModelSerializer):
    branch_title = serializers.CharField(source='branch.title', read_only=True)
    class Meta:
        model = Checkpoint
        fields = ['id','title','type','is_active','branch','branch_title']

class AgencySerializer(serializers.ModelSerializer):
    class Meta:
        model = Agency
        fields = ['id','title','inn','phone','email','is_active']

class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all().order_by('title')
    serializer_class = BranchSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active']

class CheckpointViewSet(viewsets.ModelViewSet):
    queryset = Checkpoint.objects.select_related('branch').all().order_by('branch__title','title')
    serializer_class = CheckpointSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['branch','type','is_active']

class AgencyViewSet(viewsets.ModelViewSet):
    queryset = Agency.objects.all().order_by('title')
    serializer_class = AgencySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active']
