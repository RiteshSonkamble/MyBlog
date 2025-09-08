from django.shortcuts import render, redirect,HttpResponse
from .models import Post,Content
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.core.mail import send_mail

# Create your views here.
def create_post(request):
    if request.method == 'GET':
        return render(request,'create_post.html')
    else:
        title=request.POST['title']
        body=request.POST['content']
    # print(title)
    # print(body)

    context={}
    c=Content.objects.create(tit=title,cont=body)
    c.save()
    return render(request,'dashboard.html')

def dashboard(request):
    m=Content.objects.all()
    d={}
    d['data']=m
    return render(request,'dashboard.html',d)

def mdelete(request,mid):
    m=Content.objects.filter(id=mid)
    m.delete()
    return redirect('/dashboard')

def medit(request,mid):
    if request.method=='GET':
        m=Content.objects.filter(id=mid)
        d={}
        d['data']=m
        return render(request,'edit.html',d)
    else:
        title=request.POST['title']
        body=request.POST['content']

        m=Content.objects.filter(id=mid)
        m.update(tit=title,cont=body)
        return redirect('/dashboard')
    
def register(request):
    if request.method=='GET':
        return render(request,'register.html')
    else:
        name=request.POST['uname']
        email=request.POST['uemail']
        p=request.POST['upass']
        cp=request.POST['ucpass']

        context={}
        if name=="" or email=="" or p=="" or cp=="":
            #print('All feilds are Mandetory...!!!')
            context['errmsg']='All feilds are Mandetory...!!!'
            return render(request,'register.html',context)
        elif len(p)<8:
            # print('Password must be minimum 8  characters')
            context['errmsg']='Password must be minimum 8  characters'
            return render(request,'register.html',context)
        elif p!=cp:
            # print('Password must be same')
            context['errmsg']='Password must be same'
            return render(request,'register.html',context)
        else:
            try:
                u=User.objects.create(username=name,email=email)
                u.set_password(p)
                u.save()
                return redirect('/login')
            # For user already exits 
            except Exception:
                context['errmsg']='User already Exits'
            return render(request,'register.html',context)

def user_login(request):
    if request.method=='GET':
        return render(request,'login.html')
    else:
        name=request.POST['uname']
        p=request.POST['upass']
        # print(name)
        # print(p)

        u=authenticate(username=name,password=p)
        #print(u)
        #print(p)
        # if u!=None:
        if u is not None:
            # print('Login Successfull')
            login(request,u)
            return redirect('/price')
        else:
            #print('invalid')
            context={}
            context['errmsg']='Invalid Credentail'
            return render(request,'login.html',context)
        

def user_logout(request):
     logout (request)
     return redirect('/price')

def price(request):
    return render(request,'pay.html')


def pay(request):
     return render(request,'pay.html')


def paymentsuccess(request):
    sub='Payment successfull'
    frm='riteshsonkamble31@gmail.com'
    msg='Thanks Your Payment Has been Done Successfully'

    u=User.objects.filter(id=request.user.id)
    to=u[0].email

    send_mail(
        sub,
        msg,
        frm,
        [to],
        fail_silently=False
    )
    return render(request,'paymentsuccess.html')
    

        


