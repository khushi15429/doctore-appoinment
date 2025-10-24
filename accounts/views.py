from django.contrib import messages, auth
from django.http import HttpResponseRedirect ,request
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.views.generic import CreateView, FormView, RedirectView
from accounts.forms import *
from accounts.models import User
from accounts.models import Doctor


class RegisterPatientView(CreateView):
    """
        Provides the ability to register as a Patient.
    """
    model = User
    form_class = PatientRegistrationForm
    template_name = 'accounts/patient/register.html'
    success_url = '/'

    extra_context = {
        'title': 'Register'
    }
    def form_valid(self, form):
        """
        Called when the form is valid. Saves the user and sets the password.
        """
        user = form.save(commit=False)
        user.set_password(form.cleaned_data.get("password1"))
        user.role = "patient"
        user.save()
        return super().form_valid(form)

    def form_invalid(self, form):
        """
        Called when the form is invalid. Prints form errors for debugging.
        """
        print(form.errors)  # Debugging: Print form errors to the console
        return super().form_invalid(form)


    def dispatch(self, request, *args, **kwargs):
        # if self.request.user.is_authenticated:
        #     return HttpResponseRedirect(self.get_success_url())
        return super().dispatch(self.request, *args, **kwargs)
    
    def get_success_url(self):
        """
        Returns the success URL. Avoids accessing self.object during GET requests.
        """
        return self.success_url

    def post(self, request, *args, **kwargs):

        form = self.form_class(data=request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data.get("password1")
            user.set_password(password)
            user.save()
            return redirect('accounts:login')
        else:
            return render(request, 'accounts/patient/register.html', {'form': form})


class RegisterDoctorView(CreateView):
    """
       Provides the ability to register as a Doctor.
    """
    model = User
    form_class = DoctorRegistrationForm
    template_name = 'accounts/doctor/register.html'
    success_url = '/'

    extra_context = {
        'title': 'Register'
    }
    


    def form_valid(self, form):
        """
        Called when the form is valid. Saves the form and sets self.object.
        """
        self.object = form.save(commit=False)
        password = form.cleaned_data.get("password1")
        self.object.set_password(password)
        self.object.save()
        return super().form_valid(form)
    
    def dispatch(self, request, *args, **kwargs):
        # if request.user.is_authenticated:
        #     return HttpResponseRedirect(self.get_success_url())
        return super().dispatch(self.request, *args, **kwargs)
    
    def get_success_url(self):
        """
        Returns the success URL. Avoids accessing self.object during GET requests.
        """
        return self.success_url

    def post(self, request, *args, **kwargs):

        form = self.form_class(data=request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            print(f"User role: {user.role}")
            password = form.cleaned_data.get("password1")
            user.set_password(password)
            user.save()
            self.object = user
            return redirect('accounts:login')
        else:
            return render(request, 'accounts/doctor/register.html', {'form': form})


class LoginView(FormView):
    """
        Provides the ability to login as a user with an email and password
    """
    success_url = '/'
    form_class = UserLoginForm
    template_name = 'accounts/login.html'

    extra_context = {
        'title': 'Login'
    }

    def dispatch(self, request, *args, **kwargs):
        # if self.request.user.is_authenticated:
        #     return HttpResponseRedirect(self.get_success_url())
        return super().dispatch(self.request, *args, **kwargs)

    def get_success_url(self):
        if 'next' in self.request.GET and self.request.GET['next'] != '':
            return self.request.GET['next']
        else:
            return self.success_url

    def get_form_class(self):
        return self.form_class

    def form_valid(self, form):
        auth.login(self.request, form.get_user())
        return HttpResponseRedirect(self.get_success_url())

    def form_invalid(self, form):
        """If the form is invalid, render the invalid form."""
        return self.render_to_response(self.get_context_data(form=form))


class LogoutView(RedirectView):
    """
        Provides users the ability to logout
    """
    url = '/login'

    def get(self, request, *args, **kwargs):
        auth.logout(request)
        messages.success(request, 'You are now logged out')
        return super(LogoutView, self).get(request, *args, **kwargs)
    
def form_invalid(self, form):
    print(form.errors)  # Debug form errors
    return super().form_invalid(form)

