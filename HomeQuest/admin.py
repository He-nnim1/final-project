from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group, Permission, User
from HomeQuest.models import House, Enquiry, LandlordRequest

admin.site.site_title = "HomeQuest"
admin.site.site_header = "HomeQuest MIS"
admin.site.index_title = "HomeQuest MIS Administration"


@admin.register(House)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'type','location', 'is_available')
    search_fields = ('name', 'location', 'type')
    list_filter = ('type', 'is_available')
    ordering = ('name', '-price')


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):

    list_display = ('house_name', 'tenant','recipient_email', 'status', 'date_sent'
    )

    search_fields = ('house__name','tenant__username', 'recipient_email'
    )

    list_filter = ('status', 'date_sent')
    ordering = ('-date_sent',)

    @admin.display(description='House Name')
    def house_name(self, obj):
        return obj.house.name

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_role', 'is_staff')
    def user_role(self, obj):
        return ', '.join(obj.groups.values_list('name', flat=True)) or 'No role assigned'

    user_role.short_description = 'User Role'


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


@admin.register(LandlordRequest)
class LandlordRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'status', 'date_requested')
    search_fields = ('user__username', 'user__email', 'phone_number' )
    list_filter = ('status', 'date_requested')
    ordering = ('-date_requested',)

    actions = ['approve_requests', 'reject_requests']

    @admin.action(description='Approve selected landlord applications')
    def approve_requests(self, request, queryset):

        # Get or create the Landlords and Tenants groups
        landlord_group, created = Group.objects.get_or_create(name='Landlord')

        tenant_group, created = Group.objects.get_or_create(name='Tenant')

        # Get the permissions associated with the House model
        house_permissions = Permission.objects.filter(
            content_type__app_label=House._meta.app_label,
            content_type__model=House._meta.model_name,
            codename__in=[
                'add_house',
                'change_house',
                'delete_house',
                'view_house',
            ]
        )

        # Assign House permissions to the Landlords group
        landlord_group.permissions.add(*house_permissions)

        for application in queryset:
            application.status = 'Approved'
            application.save()

            # Move the user from Tenants to Landlords
            application.user.groups.remove(tenant_group)
            application.user.groups.add(landlord_group)

        self.message_user(
            request,
            'Selected landlord applications have been approved.'
        )

    @admin.action(description='Reject selected landlord applications')
    def reject_requests(self, request, queryset):

        for application in queryset:
            application.status = 'Rejected'
            application.save()

        self.message_user(
            request,
            'Selected landlord applications have been rejected.'
        )