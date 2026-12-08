from django.test import TestCase
from django.urls import reverse
from .models import StickyNote


class StickyNoteTests(TestCase):

    def setUp(self):
        self.note = StickyNote.objects.create(
            title="Test Note",
            content="This is a test note."
        )

    # Test that the homepage loads and displays notes
    def test_note_list(self):
        response = self.client.get(reverse('note_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    # Test that an individual note can be displayed
    def test_note_detail(self):
        response = self.client.get(
            reverse('note_detail', args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This is a test note.")

    # Test that a new note can be saved
    def test_create_note(self):
        response = self.client.post(
            reverse('note_create'),
            {
                'title': 'New Note',
                'content': 'New note content.'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            StickyNote.objects.filter(title='New Note').exists()
        )

    # Test that an existing note can be edited
    def test_update_note(self):
        response = self.client.post(
            reverse('note_update', args=[self.note.pk]),
            {
                'title': 'Updated Note',
                'content': 'Updated content.'
            }
        )

        self.assertEqual(response.status_code, 302)

        self.note.refresh_from_db()

        self.assertEqual(self.note.title, 'Updated Note')
        self.assertEqual(self.note.content, 'Updated content.')

    # Test that a note can be deleted
    def test_delete_note(self):
        response = self.client.post(
            reverse('note_delete', args=[self.note.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            StickyNote.objects.filter(pk=self.note.pk).exists()
        )

    # Test that a note without a title cannot be saved
    def test_invalid_note_form(self):
        response = self.client.post(
            reverse('note_create'),
            {
                'title': '',
                'content': 'A note without a title.'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(StickyNote.objects.count(), 1)
