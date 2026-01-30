from django.db import models
from django.contrib.auth.models import AbstractUser


class UserProfile(AbstractUser):
    user_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    user_network = models.URLField(null=True, blank=True)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.username


class Follow(models.Model):
    follower = models.ForeignKey(UserProfile, related_name='following', on_delete=models.CASCADE)
    following = models.ForeignKey(UserProfile, related_name='followers', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')


class Hashtag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.name}"



class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='posts')
    music = models.FileField(upload_to='post_music/', null=True, blank=True)
    hashtags = models.ManyToManyField(Hashtag, blank=True, related_name='posts')
    description = models.TextField(null=True, blank=True)
    tagged_people = models.ManyToManyField(UserProfile, blank=True, related_name='tagged_in_posts')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post by {self.user.username} at {self.created_date}"



class Content(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='contents')
    file = models.FileField(upload_to='post_contents/')

    def __str__(self):
        return f"Content for Post {self.post.id}"



class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    like = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')



class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username} on Post {self.post.id}"



class CommentLike(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('comment', 'user')



class SavePost(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='saved_posts')


class SavePostItem(models.Model):
    save_post = models.ForeignKey(SavePost, on_delete=models.CASCADE, related_name='items')
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('save_post', 'post')



class Stories(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='stories')
    file = models.FileField(upload_to='stories/')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Story by {self.user.username} at {self.created_date}"


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    created_date = models.DateField(auto_now_add=True)

class Message(models.Model):
    chat = models.ForeignKey(Chat,on_delete=models.CASCADE)
    author = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    text = models.TextField(null=True,blank=True)
    image = models.ImageField(upload_to='images',null=True,blank=True)
    video = models.FileField(upload_to='videos',null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)





