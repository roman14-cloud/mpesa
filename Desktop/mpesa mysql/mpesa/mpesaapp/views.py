from django.shortcuts import render
from django_daraja.mpesa.core import MpesaClient
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from.models import payment

# Create your views here.
def index(request):
    return render(request,'index.html')
def pay_now(request):
    if request.method=='POST':
        phone_number=request.POST['phone']
        amount=int(request.POST['amount'])
        account_reference='operalab'
        transaction_descrption="payment of schoolfees"
        callback_url="http://operashop.onrender.com/callback/"
        cl=MpesaClient()
        response=cl.stk_push(phone_number,amount,account_reference,transaction_descrption,callback_url)
        print(response)
         #save details in db
        payment.objects.create(phone_number=phone_number,amount=amount,status="pending",merchant_id=response.merchant_request_id)
        return HttpResponse('payment initiated')
    
    return render(request,'pay.html')
@csrf_exempt
def callback(request):
    if request.method=="POST":
        data=request.body
        print("callback data",data)
        return JsonResponse({'status':'success'})
    return JsonResponse({'status':'failure'})