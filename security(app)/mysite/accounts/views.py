from django.shortcuts import render 

from django.contrib.auth.decorators import login_required, user_passes_test 

 

@login_required 

def dashboard(request): 

    """ 

    Accessible to any logged-in user 

    """ 

    return render(request, 'accounts/dashboard.html') 

 

 

def is_admin(user): 

    """ 

    Check if user is in Admin group 

    """ 

    return user.groups.filter(name='Admin').exists() 

 

 

@login_required 

@user_passes_test(is_admin, login_url='/accounts/login/') 

def admin_page(request): 

    """ 

    Only users in Admin group can access 

    """ 

    return render(request, 'accounts/admin_page.html') 