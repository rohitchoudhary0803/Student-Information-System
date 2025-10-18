from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from .models import User, AuditLog, Notification


class UserModelTest(TestCase):
    """Test cases for User model"""
    
    def setUp(self):
        """Set up test data"""
        self.user_data = {
            'username': 'testuser',
            'email': 'test@iiitkalyani.ac.in',
            'first_name': 'Test',
            'last_name': 'User',
            'role': 'student',
            'phone': '9876543210'
        }
    
    def test_create_user(self):
        """Test user creation"""
        user = User.objects.create_user(
            username=self.user_data['username'],
            email=self.user_data['email'],
            password='testpass123',
            **{k: v for k, v in self.user_data.items() if k not in ['username', 'email']}
        )
        
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.email, 'test@iiitkalyani.ac.in')
        self.assertEqual(user.role, 'student')
        self.assertTrue(user.is_student)
        self.assertFalse(user.is_faculty)
        self.assertFalse(user.is_admin_staff)
        self.assertFalse(user.is_system_admin)
    
    def test_user_string_representation(self):
        """Test user string representation"""
        user = User.objects.create_user(
            username='testuser',
            role='faculty'
        )
        expected_str = 'testuser (Faculty)'
        self.assertEqual(str(user), expected_str)
    
    def test_user_role_properties(self):
        """Test user role property methods"""
        # Test student role
        student = User.objects.create_user(username='student', role='student')
        self.assertTrue(student.is_student)
        self.assertFalse(student.is_faculty)
        
        # Test faculty role
        faculty = User.objects.create_user(username='faculty', role='faculty')
        self.assertTrue(faculty.is_faculty)
        self.assertFalse(faculty.is_student)
        
        # Test admin role
        admin = User.objects.create_user(username='admin', role='admin')
        self.assertTrue(admin.is_admin_staff)
        self.assertFalse(admin.is_student)
        
        # Test superadmin role
        superadmin = User.objects.create_user(username='superadmin', role='superadmin')
        self.assertTrue(superadmin.is_system_admin)
        self.assertFalse(superadmin.is_student)


class AuditLogModelTest(TestCase):
    """Test cases for AuditLog model"""
    
    def setUp(self):
        """Set up test data"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com'
        )
    
    def test_create_audit_log(self):
        """Test audit log creation"""
        audit_log = AuditLog.objects.create(
            user=self.user,
            action='User login',
            details='User logged in successfully'
        )
        
        self.assertEqual(audit_log.user, self.user)
        self.assertEqual(audit_log.action, 'User login')
        self.assertEqual(audit_log.details, 'User logged in successfully')
        self.assertIsNotNone(audit_log.timestamp)
    
    def test_audit_log_string_representation(self):
        """Test audit log string representation"""
        audit_log = AuditLog.objects.create(
            user=self.user,
            action='Test action'
        )
        expected_str = f'{self.user.username} - Test action'
        self.assertEqual(str(audit_log), expected_str)


class NotificationModelTest(TestCase):
    """Test cases for Notification model"""
    
    def setUp(self):
        """Set up test data"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com'
        )
    
    def test_create_notification(self):
        """Test notification creation"""
        notification = Notification.objects.create(
            user=self.user,
            title='Test Notification',
            message='This is a test notification',
            notification_type='info'
        )
        
        self.assertEqual(notification.user, self.user)
        self.assertEqual(notification.title, 'Test Notification')
        self.assertEqual(notification.notification_type, 'info')
        self.assertFalse(notification.is_read)
    
    def test_notification_string_representation(self):
        """Test notification string representation"""
        notification = Notification.objects.create(
            user=self.user,
            title='Test Title',
            message='Test message'
        )
        expected_str = 'Test Title - testuser'
        self.assertEqual(str(notification), expected_str)


class AuthenticationViewTest(TestCase):
    """Test cases for authentication views"""
    
    def setUp(self):
        """Set up test data"""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            role='student'
        )
    
    def test_login_view_get(self):
        """Test login view GET request"""
        response = self.client.get(reverse('accounts:login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Student Information System')
    
    def test_login_view_post_valid(self):
        """Test login view POST with valid credentials"""
        response = self.client.post(reverse('accounts:login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        # Should redirect to dashboard after successful login
        self.assertEqual(response.status_code, 302)
    
    def test_login_view_post_invalid(self):
        """Test login view POST with invalid credentials"""
        response = self.client.post(reverse('accounts:login'), {
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        # Should stay on login page with error
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a correct username and password')
    
    def test_dashboard_view_authenticated(self):
        """Test dashboard view for authenticated user"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')
    
    def test_dashboard_view_unauthenticated(self):
        """Test dashboard view for unauthenticated user"""
        response = self.client.get(reverse('accounts:dashboard'))
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
    
    def test_profile_view_authenticated(self):
        """Test profile view for authenticated user"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('accounts:profile'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'User Profile')
    
    def test_logout_view(self):
        """Test logout functionality"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('accounts:logout'))
        # Should redirect after logout
        self.assertEqual(response.status_code, 302)


class RoleBasedAccessTest(TestCase):
    """Test cases for role-based access control"""
    
    def setUp(self):
        """Set up test users with different roles"""
        self.student = User.objects.create_user(
            username='student',
            password='pass123',
            role='student'
        )
        self.faculty = User.objects.create_user(
            username='faculty',
            password='pass123',
            role='faculty'
        )
        self.admin = User.objects.create_user(
            username='admin',
            password='pass123',
            role='admin'
        )
    
    def test_student_dashboard_access(self):
        """Test student can access dashboard"""
        self.client.login(username='student', password='pass123')
        response = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(response.status_code, 200)
        # Check for student-specific content
        self.assertContains(response, 'Student')
    
    def test_faculty_dashboard_access(self):
        """Test faculty can access dashboard"""
        self.client.login(username='faculty', password='pass123')
        response = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(response.status_code, 200)
        # Check for faculty-specific content
        self.assertContains(response, 'Faculty')
    
    def test_admin_dashboard_access(self):
        """Test admin can access dashboard"""
        self.client.login(username='admin', password='pass123')
        response = self.client.get(reverse('accounts:dashboard'))
        self.assertEqual(response.status_code, 200)
        # Check for admin-specific content
        self.assertContains(response, 'Total Students')
