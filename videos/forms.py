from django import forms
from .models import Video


class VideoUploadForm(forms.ModelForm):
    """Form for uploading videos"""
    
    class Meta:
        model = Video
        fields = ['title', 'description', 'video_file']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter video title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter video description (optional)'
            }),
            'video_file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'video/*'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].required = True
        self.fields['description'].required = False
        
        # Add help text
        self.fields['video_file'].help_text = (
            'Upload a video file. Supported formats: MP4, AVI, MOV, MKV. '
            'Maximum size: 50MB'
        )
    
    def clean_video_file(self):
        """Validate video file"""
        video_file = self.cleaned_data.get('video_file')
        
        if video_file:
            # Check file size (50MB limit)
            if video_file.size > 50 * 1024 * 1024:
                raise forms.ValidationError('File size must be less than 50MB.')
            
            # Check file extension
            allowed_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm']
            file_extension = video_file.name.lower().split('.')[-1]
            if f'.{file_extension}' not in allowed_extensions:
                raise forms.ValidationError(
                    f'Invalid file format. Allowed formats: {", ".join(allowed_extensions)}'
                )
        
        return video_file