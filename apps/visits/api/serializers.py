from rest_framework import serializers
from apps.visits.models import Visit

class VisitReadSerializer(serializers.ModelSerializer):
    branch_title = serializers.CharField(source='branch.title', read_only=True)
    checkpoint_title = serializers.CharField(source='checkpoint.title', read_only=True)
    agency_title = serializers.CharField(source='agency.title', read_only=True)

    class Meta:
        model = Visit
        fields = [
            'id','entry_time','exit_time',
            'is_vehicle','fio','iin','phone','car_plate','ttn',
            'purpose','branch','checkpoint','agency',
            'branch_title','checkpoint_title','agency_title',
        ]
        read_only_fields = ['id','entry_time','exit_time']

class EntryRequestSerializer(serializers.Serializer):
    is_vehicle = serializers.BooleanField()
    fio = serializers.CharField(required=False, allow_blank=True)
    iin = serializers.CharField(required=False, allow_blank=True)
    phone = serializers.CharField(required=False, allow_blank=True)
    car_plate = serializers.CharField(required=False, allow_blank=True)
    ttn = serializers.CharField(required=False, allow_blank=True)
    purpose_id = serializers.UUIDField()
    branch_id = serializers.UUIDField()
    checkpoint_id = serializers.UUIDField()
    agency_id = serializers.UUIDField(required=False, allow_null=True)

    def validate(self, data):
        if not (data.get('iin') or data.get('car_plate') or data.get('fio')):
            raise serializers.ValidationError('Укажите ИИН или ФИО или госномер')
        return data

class ExitRequestSerializer(serializers.Serializer):
    visit_id = serializers.UUIDField()
