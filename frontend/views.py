from django.shortcuts import render
from django.http import HttpResponse
from frontend.models import *

# Create your views here.

def insert_into_topic(request):
    if request.method == 'POST':
        tn=request.POST['tn']
        TO=Topic.objects.get_or_create(topic_name=tn)


    return render(request,'insert_into_topic.html')

def insert_into_webpage(request):
    # if request.method == 'POST':
    #     tn=request.POST['tn']
    #     tno=Topic.objects.filter(topic_name=tn)[0]
    #     if tno:
    #         nn=request.POST['nn']
    #         un=request.POST['un']
    #         en=request.POST['en']
    #     else:
    #         return HttpResponse('Topic is not available')
        
    #     TWO=Webpage.objects.get_or_create(topic_name=tno,name=nn,url=un,email=en)
    ATO=Topic.objects.all()
    d={'ATO':ATO}

    if request.method == 'POST':
        tn=request.POST['tn']
        nn=request.POST['nn']
        un=request.POST['un']
        en=request.POST['en']

        TO=Topic.objects.get(topic_name=tn)
        TWO=Webpage.objects.get_or_create(topic_name=TO,name=nn,url=un,email=en)
        


    return render(request,'insert_into_webpage.html',d)

def insert_into_accessrecord(request):
    # if request.method == 'POST':
    #     nn=request.POST['nn']
    #     wno=Webpage.objects.filter(name=nn)[0]
    #     if wno:
    #         an=request.POST['an'] 
    #         dn=request.POST['dn']
    #     else:
    #         return HttpResponse('Webpage name is not available')
        
    #     TWAO=AccessRecord.objects.get_or_create(name=wno,author=an,date=dn)

    AWO=Webpage.objects.all()
    d={'AWO':AWO}

    if request.method == 'POST':
        nn=request.POST['nn']
        an=request.POST['an'] 
        dn=request.POST['dn']

        WO=Webpage.objects.get(id=nn)
        ARO=AccessRecord.objects.get_or_create(name=WO,author=an,date=dn)

    return render(request,'insert_into_accessrecord.html',d)


def select_multiple(request):
    ATO=Topic.objects.all()
    d={'ATO':ATO}

    if request.method=='POST':
        LTN=request.POST.getlist('LTN')
        EWQS=Webpage.objects.none()
        for TN in LTN:
            EWQS=EWQS| Webpage.objects.filter(topic_name=TN)
        d1={'EWQS':EWQS}
        return render(request,'display_webpages.html',d1)

    return render(request,'select_multiple.html',d)

def checkbox(request):
    ATO=Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'checkbox.html',d)