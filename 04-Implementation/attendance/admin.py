from django.contrib import admin
from .models import Attendance, AttendanceSummary


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Attendance admin configuration"""
    
    list_display = ('student', 'course', 'date', 'status', 'marked_by', 'marked_at')
    list_filter = ('status', 'date', 'course', 'marked_by')
    search_fields = ('student__roll_number', 'course__course_code', 'student__first_name', 'student__last_name')
    ordering = ('-date', 'course', 'student')
    
    fieldsets = (
        ('Attendance Information', {
            'fields': ('student', 'course', 'date', 'status')
        }),
        ('Tracking Information', {
            'fields': ('marked_by', 'marked_at', 'notes')
        })
    )
    
    readonly_fields = ('marked_at',)
    
    actions = ['mark_as_present', 'mark_as_absent', 'mark_as_late']
    
    def mark_as_present(self, request, queryset):
        queryset.update(status='present')
        self.message_user(request, f'{queryset.count()} attendance records marked as present.')
    mark_as_present.short_description = 'Mark selected records as present'
    
    def mark_as_absent(self, request, queryset):
        queryset.update(status='absent')
        self.message_user(request, f'{queryset.count()} attendance records marked as absent.')
    mark_as_absent.short_description = 'Mark selected records as absent'
    
    def mark_as_late(self, request, queryset):
        queryset.update(status='late')
        self.message_user(request, f'{queryset.count()} attendance records marked as late.')
    mark_as_late.short_description = 'Mark selected records as late'


@admin.register(AttendanceSummary)
class AttendanceSummaryAdmin(admin.ModelAdmin):
    """Attendance Summary admin configuration"""
    
    list_display = ('student', 'course', 'total_classes', 'classes_attended', 'attendance_percentage', 'is_low_attendance')
    list_filter = ('course', 'attendance_percentage')
    search_fields = ('student__roll_number', 'course__course_code')
    ordering = ('student', 'course')
    
    readonly_fields = ('total_classes', 'classes_attended', 'classes_missed', 'attendance_percentage', 'last_updated')
    
    actions = ['update_summaries']
    
    def update_summaries(self, request, queryset):
        for summary in queryset:
            summary.update_summary()
        self.message_user(request, f'{queryset.count()} attendance summaries updated.')
    update_summaries.short_description = 'Update selected attendance summaries'
    
    def is_low_attendance(self, obj):
        return obj.is_low_attendance
    is_low_attendance.boolean = True
    is_low_attendance.short_description = 'Low Attendance'
