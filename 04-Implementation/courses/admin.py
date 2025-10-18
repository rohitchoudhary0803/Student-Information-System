from django.contrib import admin
from .models import Course, CourseFaculty, Enrollment, Assessment


class CourseFacultyInline(admin.TabularInline):
    """Inline admin for faculty assignments"""
    model = CourseFaculty
    extra = 1


class AssessmentInline(admin.TabularInline):
    """Inline admin for course assessments"""
    model = Assessment
    extra = 1
    fields = ('assessment_name', 'assessment_type', 'max_marks', 'weightage', 'due_date')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Course admin configuration"""
    
    list_display = ('course_code', 'course_name', 'semester', 'credits', 'max_capacity', 'enrolled_count', 'is_active')
    list_filter = ('semester', 'is_active', 'credits')
    search_fields = ('course_code', 'course_name')
    ordering = ('course_code',)
    
    inlines = [CourseFacultyInline, AssessmentInline]
    
    fieldsets = (
        ('Course Information', {
            'fields': ('course_code', 'course_name', 'description')
        }),
        ('Academic Details', {
            'fields': ('semester', 'credits', 'max_capacity')
        }),
        ('Prerequisites', {
            'fields': ('prerequisites',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('prerequisites',)
    
    def enrolled_count(self, obj):
        return obj.enrolled_count
    enrolled_count.short_description = 'Enrolled Students'


@admin.register(CourseFaculty)
class CourseFacultyAdmin(admin.ModelAdmin):
    """Course Faculty admin configuration"""
    
    list_display = ('course', 'faculty', 'role', 'assigned_date', 'is_active')
    list_filter = ('role', 'is_active', 'assigned_date')
    search_fields = ('course__course_code', 'faculty__first_name', 'faculty__last_name')
    ordering = ('course', 'role')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """Enrollment admin configuration"""
    
    list_display = ('student', 'course', 'status', 'final_grade', 'grade_points', 'enrollment_date')
    list_filter = ('status', 'course__semester', 'enrollment_date')
    search_fields = ('student__roll_number', 'course__course_code')
    ordering = ('-enrollment_date',)
    
    fieldsets = (
        ('Enrollment Information', {
            'fields': ('student', 'course', 'enrollment_date', 'status')
        }),
        ('Grade Information', {
            'fields': ('final_grade', 'grade_points', 'credits_earned')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at', 'credits_earned')
    
    actions = ['mark_as_completed', 'mark_as_dropped']
    
    def mark_as_completed(self, request, queryset):
        queryset.update(status='completed')
        self.message_user(request, f'{queryset.count()} enrollments marked as completed.')
    mark_as_completed.short_description = 'Mark selected enrollments as completed'
    
    def mark_as_dropped(self, request, queryset):
        queryset.update(status='dropped')
        self.message_user(request, f'{queryset.count()} enrollments marked as dropped.')
    mark_as_dropped.short_description = 'Mark selected enrollments as dropped'


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    """Assessment admin configuration"""
    
    list_display = ('assessment_name', 'course', 'assessment_type', 'max_marks', 'weightage', 'due_date', 'is_active')
    list_filter = ('assessment_type', 'is_active', 'course__semester')
    search_fields = ('assessment_name', 'course__course_code')
    ordering = ('course', 'due_date')
    
    fieldsets = (
        ('Assessment Information', {
            'fields': ('course', 'assessment_name', 'assessment_type', 'description')
        }),
        ('Grading Details', {
            'fields': ('max_marks', 'weightage')
        }),
        ('Schedule', {
            'fields': ('due_date',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ('created_at', 'updated_at')
