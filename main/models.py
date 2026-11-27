from django.db import models

class Student(models.Model):
    SEX = [('Male', 'Male'), ('Female', 'Female')]
    STATUS = [('Enrolled', 'Enrolled'), ('Pending', 'Pending'), ('Dropped', 'Dropped')]

    # Personal Info
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50)
    birthdate = models.DateField()
    sex = models.CharField(max_length=10, choices=SEX)
    civil_status = models.CharField(max_length=20, default='Single')
    email = models.EmailField()
    contact_number = models.CharField(max_length=20)
    address = models.TextField()

    # Background Info
    elementary = models.CharField(max_length=100, blank=True)
    high_school = models.CharField(max_length=100, blank=True)
    last_school_attended = models.CharField(max_length=100, blank=True)
    year_graduated = models.CharField(max_length=4, blank=True)

    # Guardian Info
    guardian_name = models.CharField(max_length=100)
    guardian_relationship = models.CharField(max_length=50)
    guardian_contact = models.CharField(max_length=20)

    # Enrollment Info
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=20)
    section = models.CharField(max_length=20)
    status = models.CharField(max_length=10, choices=STATUS, default='Pending')
    date_enrolled = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    @property
    def full_name(self):
        return f"{self.last_name}, {self.first_name} {self.middle_name}".strip()

    @property
    def initials(self):
        return f"{self.first_name[:1]}{self.last_name[:1]}".upper()

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"