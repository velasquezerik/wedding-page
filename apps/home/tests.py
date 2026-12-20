import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from apps.home.models import Photo, Video


@pytest.mark.django_db
@pytest.mark.parametrize('method', ['get', 'post'])
@pytest.mark.parametrize('signed_in', [False, True])
def test_upload_rejects_non_staff(client, django_user_model, method, signed_in):
    if signed_in:
        client.force_login(django_user_model.objects.create_user('guest'))

    response = getattr(client, method)(reverse('home:upload'))

    assert response.status_code == 302
    assert response.url.startswith(reverse('admin:login'))
    assert not Photo.objects.exists()


def test_upload_allows_staff(admin_client):
    assert admin_client.get(reverse('home:upload')).status_code == 200


MP4 = b'\x00\x00\x00\x18ftypmp42' + b'\x00' * 32
WEBM = b'\x1a\x45\xdf\xa3' + b'\x00' * 32


@pytest.fixture
def media(settings, tmp_path):
    settings.MEDIA_ROOT = str(tmp_path)


@pytest.mark.parametrize('name, content', [('dance.mp4', MP4), ('toast.webm', WEBM)])
def test_upload_video_then_play_and_download(admin_client, client, media, name, content):
    admin_client.post(reverse('home:upload'), {'videos': SimpleUploadedFile(name, content)})
    video = Video.objects.get()

    assert video.file.url in client.get(reverse('home:videos')).content.decode()
    response = client.get(reverse('home:download_video', args=[video.id]))
    assert response['Content-Disposition'].startswith('attachment')
    assert b''.join(response.streaming_content) == content


@pytest.mark.parametrize('name, content', [('notes.txt', MP4), ('fake.mp4', b'<html></html>')])
def test_upload_rejects_non_video(admin_client, media, name, content):
    response = admin_client.post(reverse('home:upload'), {'videos': SimpleUploadedFile(name, content)})

    assert name in response.content.decode()
    assert not Video.objects.exists()
