from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Item(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="items")  # 소유자
    title = models.CharField(max_length=200)  # 할 일 제목
    done = models.BooleanField(default=False)  # 완료 여부
    created_at = models.DateTimeField(auto_now_add=True)  # 생성 시각

    def __str__(self):
        return f"{self.title} ({'완료' if self.done else '미완료'})"
