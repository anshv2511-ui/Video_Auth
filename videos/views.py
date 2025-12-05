from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from .models import Video
from .forms import VideoUploadForm


@login_required
def video_list_view(request):
    """Display list of user's uploaded videos"""
    # Get search query
    search_query = request.GET.get('search', '')
    
    # Base queryset for current user's videos
    videos = Video.objects.filter(user=request.user)
    
    # Apply search filter
    if search_query:
        videos = videos.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Get filter by status
    status_filter = request.GET.get('status', '')
    if status_filter in ['verified', 'duplicate']:
        videos = videos.filter(status=status_filter)
    
    # Pagination
    paginator = Paginator(videos, 10)  # Show 10 videos per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Statistics
    total_videos = Video.objects.filter(user=request.user).count()
    verified_count = Video.objects.filter(user=request.user, status='verified').count()
    duplicate_count = Video.objects.filter(user=request.user, status='duplicate').count()
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        'total_videos': total_videos,
        'verified_count': verified_count,
        'duplicate_count': duplicate_count,
    }
    
    return render(request, 'videos/video_list.html', context)


@login_required
def upload_video_view(request):
    """Handle video upload"""
    if request.method == 'POST':
        form = VideoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            video = form.save(commit=False)
            video.user = request.user
            
            try:
                video.save()
                
                if video.status == 'duplicate':
                    messages.warning(
                        request, 
                        f'Video "{video.title}" was uploaded successfully, but marked as DUPLICATE. '
                        f'A video with the same content already exists.'
                    )
                else:
                    messages.success(
                        request, 
                        f'Video "{video.title}" was uploaded successfully and marked as VERIFIED!'
                    )
                
                return redirect('videos:video_list')
                
            except Exception as e:
                messages.error(request, f'Error uploading video: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = VideoUploadForm()
    
    return render(request, 'videos/upload_video.html', {'form': form})


@login_required
def video_detail_view(request, video_id):
    """Display detailed view of a specific video"""
    video = get_object_or_404(Video, id=video_id, user=request.user)
    
    # Get duplicate videos if this is a duplicate
    duplicate_videos = []
    if video.status == 'duplicate':
        duplicate_videos = video.get_duplicate_videos()
    
    context = {
        'video': video,
        'duplicate_videos': duplicate_videos,
    }
    
    return render(request, 'videos/video_detail.html', context)


@login_required
def delete_video_view(request, video_id):
    """Delete a video"""
    video = get_object_or_404(Video, id=video_id, user=request.user)
    
    if request.method == 'POST':
        video_title = video.title
        video.delete()
        messages.success(request, f'Video "{video_title}" has been deleted successfully.')
        return redirect('videos:video_list')
    
    return render(request, 'videos/confirm_delete.html', {'video': video})


@login_required
def video_stats_api(request):
    """API endpoint for video statistics"""
    stats = {
        'total': Video.objects.filter(user=request.user).count(),
        'verified': Video.objects.filter(user=request.user, status='verified').count(),
        'duplicate': Video.objects.filter(user=request.user, status='duplicate').count(),
    }
    return JsonResponse(stats)