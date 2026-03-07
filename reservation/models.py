from django.db import models


class Reservation(models.Model):
    STATUS_CONFIRMED = 'confirmed'
    STATUS_CANCELLED = 'cancelled'
    STATUS_VISITED = 'visited'
    STATUS_CHOICES = [
        (STATUS_CONFIRMED, '予約確定'),
        (STATUS_CANCELLED, 'キャンセル'),
        (STATUS_VISITED, '来店済み'),
    ]

    customer_name = models.CharField('お客様名', max_length=100)
    phone = models.CharField('電話番号', max_length=20)
    email = models.EmailField('メールアドレス', blank=True)
    date = models.DateField('予約日')
    time = models.TimeField('予約時間')
    party_size = models.PositiveIntegerField('人数')
    status = models.CharField('ステータス', max_length=20, choices=STATUS_CHOICES, default=STATUS_CONFIRMED)
    memo = models.TextField('メモ', blank=True)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        ordering = ['date', 'time']
        verbose_name = '予約'
        verbose_name_plural = '予約一覧'

    def __str__(self):
        return f'{self.date} {self.time} - {self.customer_name}（{self.party_size}名）'
