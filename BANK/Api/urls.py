from django.urls import path, include
from rest_framework import routers
from BANK.Api.views import BankdetailCRUDCBV
from BANK.Api.views import TransactCRUDCBV

router = routers.DefaultRouter()
router.register('bank', BankdetailCRUDCBV)
router.register('trans', TransactCRUDCBV)

urlpatterns = [

    path('', include(router.urls))
]

# http://127.0.0.1:8000/api/bank/
# http://127.0.0.1:8000/api/trans/