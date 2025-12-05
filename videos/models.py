from django.db import models
from django.contrib.auth.models import User
import hashlib
import os


def video_upload_path(instance, filename):
    """Generate upload path for video files"""
    # Upload to MEDIA_ROOT/videos/user_id/filename
    return f'videos/{instance.user.id}/{filename}'


class Video(models.Model):
    """Video model with SHA-256 hash for duplicate detection"""
    STATUS_CHOICES = [
        ('verified', 'Verified'),
        ('duplicate', 'Duplicate'),
    ]
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    video_file = models.FileField(upload_to=video_upload_path)
    sha256_hash = models.CharField(max_length=64, unique=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='verified')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    file_size = models.BigIntegerField(default=0)  # Store file size in bytes
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.title} - {self.user.username} ({self.status})"
    
    def save(self, *args, **kwargs):
        """Override save to generate SHA-256 hash and check for duplicates"""
        if self.video_file and not self.sha256_hash:
            # Generate SHA-256 hash
            self.sha256_hash = self.generate_sha256_hash()
            self.file_size = self.video_file.size
            
            # Check for existing hash (duplicate detection)
            existing_video = Video.objects.filter(sha256_hash=self.sha256_hash).first()
            if existing_video:
                self.status = 'duplicate'
            else:
                self.status = 'verified'
        
        super().save(*args, **kwargs)
    
    def generate_sha256_hash(self):
        """Generate SHA-256 hash of the video file"""
        hash_sha256 = hashlib.sha256()
        
        # Read file in chunks to handle large files
        self.video_file.seek(0)  # Reset file pointer
        for chunk in iter(lambda: self.video_file.read(4096), b""):
            hash_sha256.update(chunk)
        
        self.video_file.seek(0)  # Reset file pointer
        return hash_sha256.hexdigest()
    
    def get_file_size_display(self):
        """Return human readable file size"""
        bytes_size = self.file_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f} TB"
    
    def get_duplicate_videos(self):
        """Get all videos with the same hash (duplicates)"""
        return Video.objects.filter(sha256_hash=self.sha256_hash).exclude(id=self.id)