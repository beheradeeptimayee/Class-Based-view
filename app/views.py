from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.forms import *
from django.views.generic import View



#  By using function based views printing a string
def fbv_string(request):
    return HttpResponse('fbv_string')


# By using Class based views printing a string

class cbv_string(View):
    def get(self,request):
        return HttpResponse('cbv_string')
    


#  By using function based views  rendering a html page


def Fbv_htmlpage(request):
    return render(request,'Fbv_htmlpage.html')


#  By using class based  views  rendering a html page

class Cbv_htmlpage(View):
    def get(self,request):
        return render(request,'Cbv_htmlpage.html')
    


#  by using function based views dealing with inserting data (POST)


def insert_by_FBV(request):
    d={'ESMFO': SchoolMF()}
    if request.method=='POST':
        SMFDO=SchoolMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('data inserted')
        else:
            return HttpResponse('Invalid Data')
        
    return render(request,'insert_by_FBV.html',d)


#  by using class  based views dealing with inserting data (POST)


class insert_by_CBV(View):
    def get(self,request):
        d={'ESMFO': SchoolMF()}
        return render(request,'insert_by_CBV.html',d)
    
    def post(self,request):
        SMFDO=SchoolMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('data inserted')
        else:
            return HttpResponse('Invalid Data')
        









