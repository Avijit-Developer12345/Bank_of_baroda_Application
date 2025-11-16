from rest_framework import viewsets
from BANK.Api.serializers import BankdetailsSerializer,TransactdetailsSerializer
from BANK.models import Bank_Details,Transact_Details
class BankdetailCRUDCBV(viewsets.ModelViewSet):
 queryset=Bank_Details.objects.all()
 serializer_class=BankdetailsSerializer

class TransactCRUDCBV(viewsets.ModelViewSet):
 queryset=Transact_Details.objects.all()
 serializer_class = TransactdetailsSerializer