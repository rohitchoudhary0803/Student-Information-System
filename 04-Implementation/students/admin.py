from django.contrib import admin
from .models import Department, Program, AcademicYear, Semester, Student, Faculty


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    """Department admin configuration"""
    
    list_display = ('department_code', 'department_name', 'head_of_department', 'is_active')
    list_filter = ('is_active', 'established_date')
    search_fields = ('department_name', 'department_code', 'head_of_department')
    ordering = ('department_name',)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    """Program admin configuration"""
    
    list_display = ('program_code', 'program_name', 'department', 'degree_type', 'duration_years', 'is_active')
    list_filter = ('degree_type', 'is_active', 'department')
    search_fields = ('program_name', 'program_code')
    ordering = ('program_name',)


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    """Academic Year admin configuration"""
    
    list_display = ('year_name', 'start_date', 'end_date', 'is_current', 'is_active')
    list_filter = ('is_current', 'is_active')
    search_fields = ('year_name',)
    ordering = ('-start_date',)
    
    actions = ['set_as_current']
    
    def set_as_current(self, request, queryset):
        # Only allow one current academic year
        if queryset.count() == 1:
            AcademicYear.objects.filter(is_current=True).update(is_current=False)
            queryset.update(is_current=True)
            self.message_user(request, 'Academic year set as current.')
        else:
            self.message_user(request, 'Please select only one academic year.', level='error')
    set_as_current.short_description = 'Set as current academic year'


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    """Semester admin configuration"""
    
    list_display = ('semester_name', 'academic_year', 'start_date', 'end_date', 'is_current', 'is_active')
    list_filter = ('semester_name', 'is_current', 'is_active', 'academic_year')
    search_fields = ('academic_year__year_name',)
    ordering = ('-academic_year__start_date', 'semester_name')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Student admin configuration"""
    
    list_display = ('roll_number', 'get_full_name', 'program', 'year_of_study', 'is_active')
    list_filter = ('program', 'year_of_study', 'is_active', 'gender')
    search_fields = ('roll_number', 'first_name', 'last_name', 'user__username')
    ordering = ('roll_number',)
    
    fieldsets = (
        ('User Account', {
            'fields': ('user',)
        }),
        ('Student Information', {
            'fields': ('roll_number', 'first_name', 'last_name', 'date_of_birth', 'gender')
        }),
        ('Contact Information', {
            'fields': ('phone', 'address', 'photo')
        }),
        ('Academic Information', {
            'fields': ('program', 'year_of_study', 'admission_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    """Faculty admin configuration"""
    
    list_display = ('employee_id', 'get_full_name', 'department', 'designation', 'is_active')
    list_filter = ('department', 'designation', 'is_active')
    search_fields = ('employee_id', 'first_name', 'last_name', 'user__username')
    ordering = ('employee_id',)
    
    fieldsets = (
        ('User Account', {
            'fields': ('user',)
        }),
        ('Faculty Information', {
            'fields': ('employee_id', 'first_name', 'last_name')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email')
        }),
        ('Professional Information', {
            'fields': ('department', 'designation', 'hire_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'
