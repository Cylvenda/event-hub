from rest_framework.views import APIView
from ..models import VendorBooking
from ..serializers import VendorBookingSerializer

class BookVendorView(APIView):
    serializer_class = VendorBookingSerializer
