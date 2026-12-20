from django.core.exceptions import ValidationError

WEBM_SIGNATURE = b'\x1a\x45\xdf\xa3'


def validate_video_content(file):
    """Check that the file starts like an MP4 or WebM video, not only its name."""
    position = file.tell()
    file.seek(0)
    header = file.read(12)
    file.seek(position)
    if header[4:8] != b'ftyp' and not header.startswith(WEBM_SIGNATURE):
        raise ValidationError('The file is not an MP4 or WebM video.')
