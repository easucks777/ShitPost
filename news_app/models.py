from django.db import models

class Category(models.Model):
    name = models.CharField("Название категории", max_length=100)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField("Заголовок поста", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    image_url = models.CharField("URL фото", max_length=500)
    content = models.TextField("Описание поста")
    created_at = models.DateTimeField(verbose_name="Дата и время публикации", auto_now_add=True)

    def __str__(self):
        return self.title
class Advertisement(models.Model):
    title = models.CharField("Название (для админки)", max_length=100)
    image_url = models.CharField("URL картинки баннера", max_length=500)
    link_url = models.CharField("Куда ведет реклама (URL)", max_length=500)
    button_text = models.CharField("Текст на кнопке", max_length=50, default="Узнать больше")
    is_active = models.BooleanField("Активна", default=True)

    def __str__(self):
        return self.title