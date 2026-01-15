from django.shortcuts import render, redirect
from lists.models import Item,List

# Create your views here.
def home_page(request):
    if request.method == "POST":
        list_ = List.objects.create()
        Item.objects.create(text=request.POST["item_text"], list=list_)
        return redirect(f'/lists/{list_.id}/')
    return render(request, "home.html")

def new_list(request):
    # 1. สร้าง List ใหม่
    list_ = List.objects.create()
    # 2. สร้าง Item ผูกกับ List นั้น
    Item.objects.create(text=request.POST['item_text'], list=list_)
    # 3. ส่งผู้ใช้ไปที่ URL ของ List นั้น (เช่น /lists/1/)
    return redirect(f'/lists/{list_.id}/')

def view_list(request, list_id):
    # 1. หาว่า List ไหน (จาก URL)
    list_ = List.objects.get(id=list_id)
    return render(request, 'list.html', {'list': list_})

def add_item(request, list_id):
    # 1. หาว่า List ไหน
    list_ = List.objects.get(id=list_id)
    # 2. สร้าง Item ใหม่ ผูกกับ List นั้น
    Item.objects.create(text=request.POST['item_text'], list=list_)
    # 3. เสร็จแล้วเด้งกลับไปที่หน้าดูรายการ (view_list)
    return redirect(f'/lists/{list_.id}/')