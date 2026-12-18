from django.db import migrations


def add_default_terms(apps, _schema_editor):
    Terms = apps.get_model("frontend", "TermsAndConditions")

    if not Terms.objects.exists():
        Terms.objects.create(
            title="Terms & Conditions",
            content="""
Welcome to MP Visit! These terms and conditions outline the rules and regulations for the use of MP Visit's website.

1. Introduction
By accessing this website, you agree to be bound by these terms.

2. Intellectual Property Rights
All website content belongs to MP Visit.

3. Use of Website
Use the website lawfully only.

4. Limitation of Liability
MP Visit is not liable for damages.

5. External Links
We are not responsible for third-party sites.

6. Changes
Terms may be updated anytime.

7. Governing Law
Governed by Indian law.

8. Contact
info@mpvisit.in
            """,
            is_active=True,
        )


class Migration(migrations.Migration):

    dependencies = [
        ("frontend", "0010_termsandconditions"),  # ← CreateModel wali file
    ]

    operations = [
        migrations.RunPython(add_default_terms),
    ]
