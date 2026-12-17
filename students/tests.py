from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentViewsTests(TestCase):
    def setUp(self):
        self.alice = Student.objects.create(
            roll_number='STU-001',
            student_name='Alice Example',
            age=20,
            gender='Female',
            department='Science',
            email='alice@example.com',
            phone='1234567890',
            marks=88.50,
        )
        Student.objects.create(
            roll_number='STU-002',
            student_name='Bob Example',
            age=21,
            gender='Male',
            department='Arts',
            email='bob@example.com',
            phone='0987654321',
            marks=76,
        )

    def test_list_searches_name_case_insensitively_and_roll_number(self):
        response = self.client.get(reverse('student_list'), {'q': 'aLiCe'})
        self.assertContains(response, 'Alice Example')
        self.assertNotContains(response, 'Bob Example')
        self.assertEqual(response.context['total_students'], 2)

        response = self.client.get(reverse('student_list'), {'q': 'STU-002'})
        self.assertContains(response, 'Bob Example')
        self.assertNotContains(response, 'Alice Example')

    def test_add_student_saves_valid_form(self):
        response = self.client.post(reverse('add_student'), {
            'roll_number': 'STU-003',
            'student_name': 'Casey Example',
            'age': 19,
            'gender': 'Other',
            'department': 'Engineering',
            'email': 'casey@example.com',
            'phone': '1122334455',
            'marks': '91.25',
        })
        self.assertRedirects(response, reverse('student_list'))
        self.assertTrue(Student.objects.filter(roll_number='STU-003').exists())

    def test_add_and_edit_render_their_named_templates(self):
        response = self.client.get(reverse('add_student'))
        self.assertTemplateUsed(response, 'students/add_student.html')

        response = self.client.get(
            reverse('edit_student', args=[self.alice.pk])
        )
        self.assertTemplateUsed(response, 'students/edit_student.html')

    def test_add_student_rejects_marks_outside_allowed_range(self):
        response = self.client.post(reverse('add_student'), {
            'roll_number': 'STU-003',
            'student_name': 'Casey Example',
            'age': 19,
            'gender': 'Other',
            'department': 'Engineering',
            'email': 'casey@example.com',
            'phone': '1122334455',
            'marks': '100.01',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Student.objects.filter(roll_number='STU-003').exists())

    def test_delete_requires_post(self):
        url = reverse('delete_student', args=[self.alice.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Student.objects.filter(pk=self.alice.pk).exists())

        response = self.client.post(url)
        self.assertRedirects(response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=self.alice.pk).exists())
