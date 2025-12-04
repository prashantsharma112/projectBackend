from django.contrib import admin
from django.contrib.auth.models import User
from django import forms
from django.http import HttpResponse
from django.utils.timezone import now
from .models import Banner, Offer, UserProfile, Tutors, \
    Testimonial, CallbackRequest, PatymentRecord, UserMembership, ActiveUserMembership, InactiveUserMembership, \
    Video, FAQ, Rating, RazorpayOrder, OurMission, Certification
from .utils.export_excel import export_as_excel



from django.contrib import admin

import datetime
import json
from openpyxl import Workbook
from django.http import HttpResponse

admin.site.site_header = "FreakFit"

admin.site.site_title = "FreakFit"

admin.site.index_title = "Welcome to Our FreakFit Admin"

admin.site.register(RazorpayOrder)


# Custom user creation form
class CustomUserCreationForm(forms.ModelForm):
    password = forms.CharField(label='Password', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'password')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Hash the password
        if commit:
            user.save()
        return user


# Custom user admin to handle user registration
class CustomUserAdmin(admin.ModelAdmin):
    form = CustomUserCreationForm
    list_display = ('username', 'first_name', 'last_name', 'is_staff', 'is_active')
    search_fields = ('username', 'first_name', 'last_name')

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        # Remove the password from the fieldsets to avoid showing it
        return fieldsets


# Unregister the default User admin and register the custom one
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')  # Assuming 'title' and 'description' exist in the Banner model
    actions = [export_as_excel]

@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'preferred_callback_time', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('preferred_callback_time', 'created_at')
    actions = [export_as_excel]
# @admin.register(Offer)
# class OfferAdmin(admin.ModelAdmin):
#     list_display = (
#         'title', 'amount', 'discount', 'duration', 'is_active')  # Ensure 'is_active' is a field in the Zylo_Offer model

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'discount', 'duration', 'is_active')
    search_fields = ('title',)
    list_filter = ('is_active', 'duration')

    # To show features field clearly in admin
    fieldsets = (
        (None, {
            'fields': ('title', 'amount', 'discount', 'duration', 'is_active')
        }),
        ('Features', {
            'fields': ('features',),
            'description': 'Add multiple features in JSON format. Example: ["Zumba", "Yoga", "Diet Plan"]'
        }),
        ('Additional Info', {
            'fields': ('description',),
        }),
    )
    actions = [export_as_excel]








@admin.register(Testimonial)
class TestimonialAsmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    actions = [export_as_excel]


@admin.register(Tutors)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'description')
    actions = [export_as_excel]

@admin.register(PatymentRecord)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('txnid', 'amount', 'status', 'payment_mode', 'email', 'phone', 'addedon')
    search_fields = ('txnid', 'email', 'phone')
    list_filter = ('status', 'payment_mode', 'addedon')
    actions = [export_as_excel]





# class UserMembershipAdmin(admin.ModelAdmin):
#     list_display = ("user", "offer", "transaction_id", "amount_paid", "start_date", "end_date", "is_active")
#     search_fields = ("user__email", "transaction_id", "offer__title")
#     list_filter = ("is_active", "start_date", "end_date")
#
# admin.site.register(UserMembership, UserMembershipAdmin)
#
#
# class ActiveSubscribersAdmin(admin.ModelAdmin):
#     list_display = ('user', 'offer', 'transaction_id', 'amount_paid', 'start_date', 'end_date', 'is_active')
#     ordering = ('-end_date',)
#     list_filter = ('offer',)
#
#     def get_queryset(self, request):
#         return UserMembership.active_subscribers.all()
#
# class InactiveSubscribersAdmin(admin.ModelAdmin):
#     list_display = ('user', 'offer', 'transaction_id', 'amount_paid', 'start_date', 'end_date', 'is_active')
#     ordering = ('-end_date',)
#     list_filter = ('offer',)
#
#     def get_queryset(self, request):
#         return UserMembership.inactive_subscribers.all()
#
# admin.site.register(UserMembership, ActiveSubscribersAdmin)  # Default model admin
# admin.site.register(UserMembership, InactiveSubscribersAdmin)  # Separate for inactive




class UserMembershipAdmin(admin.ModelAdmin):
    list_display = ("user", "offer", "transaction_id", "amount_paid", "start_date", "end_date", "is_active")
    search_fields = ("user__email", "transaction_id", "offer__title")
    list_filter = ("is_active", "start_date", "end_date")
    actions = [export_as_excel]


admin.site.register(UserMembership, UserMembershipAdmin)
admin.site.unregister(UserMembership)

class ActiveSubscribersAdmin(admin.ModelAdmin):
    list_display = ('user', 'offer', 'transaction_id', 'amount_paid', 'start_date', 'end_date', 'is_active')
    ordering = ('-end_date',)
    list_filter = ('offer',)
    actions = [export_as_excel]


    def get_queryset(self, request):
        return super().get_queryset(request).filter(end_date__gte=now(), is_active=True)

class InactiveSubscribersAdmin(admin.ModelAdmin):
    list_display = ('user', 'offer', 'transaction_id', 'amount_paid', 'start_date', 'end_date', 'is_active')
    ordering = ('-end_date',)
    list_filter = ('offer',)
    actions = [export_as_excel]


    def get_queryset(self, request):
        return super().get_queryset(request).filter(end_date__lt=now())

admin.site.register(ActiveUserMembership, ActiveSubscribersAdmin)
admin.site.register(InactiveUserMembership, InactiveSubscribersAdmin)



@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('id', 'title',)  # Fields shown in the admin panel
    search_fields = ('title',)  # Search by title and description
    list_filter = ('uploaded_at',)  # Filter by uploaded date
    ordering = ('-uploaded_at',)  # Order by most recent videos
    actions = [export_as_excel]



# Register FAQ model
@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('id', 'question', 'created_at')
    search_fields = ('question', 'answer')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    actions = [export_as_excel]




@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'score', 'description', 'created_at')  # Fields displayed in the list view
    list_filter = ('score', 'created_at')  # Add filters for easy navigation
    search_fields = ('user__username', 'description')  # Searchable fields
    ordering = ('-created_at',)  # Order by latest ratings
    actions = [export_as_excel]


@admin.register(OurMission)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image')
    search_fields = ('title',)

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image')
    search_fields = ('title',)


