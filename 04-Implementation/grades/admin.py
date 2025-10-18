from django.contrib import admin
from .models import Grade, GPA


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    """Grade admin configuration"""
    
    list_display = ('student', 'assessment', 'marks_obtained', 'grade_letter', 'grade_points', 'entered_by', 'entered_at')
    list_filter = ('grade_letter', 'assessment__course', 'assessment__assessment_type', 'entered_at')
    search_fields = ('student__roll_number', 'assessment__assessment_name', 'assessment__course__course_code')
    ordering = ('-entered_at',)
    
    fieldsets = (
        ('Grade Information', {
            'fields': ('student', 'assessment', 'marks_obtained')
        }),
        ('Calculated Grade', {
            'fields': ('grade_letter', 'grade_points'),
            'classes': ('collapse',)
        }),
        ('Tracking Information', {
            'fields': ('entered_by', 'entered_at', 'modified_at', 'comments')
        })
    )
    
    readonly_fields = ('grade_letter', 'grade_points', 'entered_at', 'modified_at')
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new grade
            obj.entered_by = request.user.faculty_profile if hasattr(request.user, 'faculty_profile') else None
        super().save_model(request, obj, form, change)


@admin.register(GPA)
class GPAAdmin(admin.ModelAdmin):
    """GPA admin configuration"""
    
    list_display = ('student', 'semester', 'semester_gpa', 'cumulative_gpa', 'total_credits_attempted', 'total_credits_earned', 'calculated_at')
    list_filter = ('semester', 'calculated_at')
    search_fields = ('student__roll_number', 'student__first_name', 'student__last_name')
    ordering = ('-calculated_at',)
    
    fieldsets = (
        ('Student Information', {
            'fields': ('student', 'semester')
        }),
        ('GPA Information', {
            'fields': ('semester_gpa', 'cumulative_gpa')
        }),
        ('Credit Information', {
            'fields': ('total_credits_attempted', 'total_credits_earned')
        }),
        ('Calculation Info', {
            'fields': ('calculated_at',)
        })
    )
    
    readonly_fields = ('semester_gpa', 'cumulative_gpa', 'total_credits_attempted', 'total_credits_earned', 'calculated_at')
    
    actions = ['recalculate_gpa']
    
    def recalculate_gpa(self, request, queryset):
        for gpa_record in queryset:
            gpa_record.calculate_gpa()
        self.message_user(request, f'{queryset.count()} GPA records recalculated.')
    recalculate_gpa.short_description = 'Recalculate selected GPA records'
