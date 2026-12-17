from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


class AdminDashboardPageTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.admin = user_model.objects.create_superuser(
            username='deployment-admin',
            email='admin@example.com',
            password='test-password-only',
        )
        self.client.force_login(self.admin)

    def test_student_list_loads_without_student_records(self):
        response = self.client.get(reverse('student_list'))

        self.assertEqual(response.status_code, 200)

    def test_take_attendance_loads_without_teacher_profiles(self):
        response = self.client.get(reverse('take_attendance'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['subjects']), [])

    def test_attendance_post_without_teacher_profile_returns_message(self):
        response = self.client.post(reverse('take_attendance'), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Create a teacher profile before taking attendance.',
        )

    def test_analytics_loads_without_teacher_or_student_records(self):
        response = self.client.get(reverse('analytics'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['all_student_data'], [])
