from django.shortcuts import redirect,render
from . forms import QRCodeForm
import qrcode
import os
from django.conf import settings

def genrate_qr_code(request):
    if request.method=='POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():
            res_name=form.cleaned_data['Restaurant_Name']
            url=form.cleaned_data['URL_Name']
            #Genrate Qr code
            qr=qrcode.make(url)
            file_name= res_name.replace(" ","_").lower()+'_menu.png'
            file_path=os.path.join(settings.MEDIA_ROOT,file_name)
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            qr.save(file_path)
            qr_url=os.path.join(settings.MEDIA_URL,file_name)
        
            context={
                'res_name': res_name,
                'qr_url':qr_url,
                'file_name': file_name,
            }
            return render(request,'qr_result.html',context)
    else:
        form = QRCodeForm()
        context= {
        'form': form,
    }
    return render(request,'genrate_qr_code.html',context)        
    