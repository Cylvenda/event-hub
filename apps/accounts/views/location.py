from rest_framework.generics import GenericAPIView, ListAPIView
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from apps.accounts.models import Region, District
from apps.accounts.serializers.custom_serializers import DistrictSerializer, RegionSerializer

class RegionListView(ListAPIView):
    queryset = Region.objects.all().order_by("name")
    serializer_class = RegionSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]


class DistrictListView(ListAPIView):
    queryset = District.objects.all().order_by("name")
    serializer_class = DistrictSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_queryset(self):
        queryset = super().get_queryset()
        region_uuid = self.request.query_params.get("region_uuid")
        if region_uuid:
            queryset = queryset.filter(region__uuid=region_uuid)
        return queryset
