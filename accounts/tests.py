<<<<<<< HEAD
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from .models import InternshipRequest


class HomePageTests(TestCase):
    def test_homepage_redirects_anonymous_users_to_login(self):
        response = self.client.get("/")

        self.assertRedirects(response, "/login/?next=/")


class ChallengeWorkflowTests(TestCase):
    password = "Safe-Password-938!"

    def create_user(self, username, role=None, **extra_fields):
        user = get_user_model().objects.create_user(
            username=username,
            password=self.password,
            **extra_fields,
        )
        if role:
            group, _ = Group.objects.get_or_create(name=role)
            user.groups.add(group)
        return user

    def test_profile_requires_login_and_displays_account_details(self):
        user = self.create_user(
            "student",
            "Student",
            email="student@example.com",
            student_id="S12345",
            faculty="Engineering",
        )
        response = self.client.get(reverse("profile"))
        self.assertRedirects(response, "/login/?next=/profile/")

        self.client.force_login(user)
        response = self.client.get(reverse("profile"))

        self.assertEqual(response.status_code, 200)
        for value in ("student", "student@example.com", "S12345", "Engineering", "Student"):
            self.assertContains(response, value)

    def test_registration_creates_student_who_can_log_in(self):
        registration_page = self.client.get(reverse("register"))
        self.assertContains(registration_page, "Create your account")
        self.assertNotContains(registration_page, "autofocus")

        response = self.client.post(
            reverse("register"),
            {
                "username": "newstudent",
                "email": "newstudent@example.com",
                "student_id": "S98765",
                "faculty": "Science",
                "password1": self.password,
                "password2": self.password,
            },
        )

        self.assertRedirects(response, reverse("login"), fetch_redirect_response=False)
        student = get_user_model().objects.get(username="newstudent")
        self.assertEqual(student.student_id, "S98765")
        self.assertEqual(student.faculty, "Science")
        self.assertTrue(student.groups.filter(name="Student").exists())
        login_page = self.client.get(reverse("login"))
        self.assertContains(login_page, "Create an account")
        self.assertContains(login_page, "Registration successful")
        self.assertNotContains(login_page, "autofocus")

        response = self.client.post(
            reverse("login"),
            {"username": "newstudent", "password": self.password},
        )
        self.assertRedirects(response, reverse("dashboard"))

    def test_student_dashboard_and_request_creation(self):
        student = self.create_user("student", "Student")
        self.client.force_login(student)

        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "My internship requests")
        self.assertContains(response, "New request")

        response = self.client.post(
            reverse("request_create"),
            {"company_name": "Example Corp", "position": "Intern"},
        )

        self.assertRedirects(response, reverse("dashboard"))
        internship_request = InternshipRequest.objects.get()
        self.assertEqual(internship_request.student, student)
        self.assertEqual(internship_request.status, InternshipRequest.Status.PENDING)

    def test_lecturer_can_review_requests_across_faculties(self):
        lecturer = self.create_user("lecturer", "Lecturer", faculty="")
        student = self.create_user("student", "Student", faculty="Engineering")
        internship_request = InternshipRequest.objects.create(
            student=student,
            company_name="Example Corp",
            position="Intern",
        )
        self.client.force_login(lecturer)

        response = self.client.get(reverse("lecturer_dashboard"))
        self.assertContains(response, "Example Corp")

        response = self.client.post(
            reverse("request_review", args=[internship_request.pk]),
            {"status": InternshipRequest.Status.APPROVED},
        )

        self.assertRedirects(response, reverse("lecturer_dashboard"))
        internship_request.refresh_from_db()
        self.assertEqual(internship_request.status, InternshipRequest.Status.APPROVED)

    def test_admin_can_manage_all_requests(self):
        admin = self.create_user("admin", "Admin")
        students = [
            self.create_user("student1", "Student", faculty="Engineering"),
            self.create_user("student2", "Student", faculty="Arts"),
        ]
        requests = [
            InternshipRequest.objects.create(
                student=students[0],
                company_name="Engineering Co",
                position="Intern",
            ),
            InternshipRequest.objects.create(
                student=students[1],
                company_name="Arts Co",
                position="Intern",
            ),
        ]
        self.client.force_login(admin)

        dashboard = self.client.get(reverse("dashboard"))
        self.assertContains(dashboard, "User controls")
        self.assertContains(dashboard, "Manage requests")
        queue = self.client.get(reverse("lecturer_dashboard"))
        self.assertContains(queue, "Engineering Co")
        self.assertContains(queue, "Arts Co")

        response = self.client.post(
            reverse("request_review", args=[requests[0].pk]),
            {"status": InternshipRequest.Status.REJECTED},
        )

        self.assertRedirects(response, reverse("lecturer_dashboard"))
        requests[0].refresh_from_db()
        self.assertEqual(requests[0].status, InternshipRequest.Status.REJECTED)

    def test_non_lecturer_cannot_access_review_queue(self):
        student = self.create_user("student", "Student")
        self.client.force_login(student)

        response = self.client.get(reverse("lecturer_dashboard"))

        self.assertEqual(response.status_code, 403)
=======
from django.test import TestCase

# Create your tests here.
>>>>>>> bc9402e45a7dcafe88edafd1810052362360dbbe
