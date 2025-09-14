from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from courses.models import Course, Module, Category
from challenges.models import Challenge


class Command(BaseCommand):
    help = 'Seed example courses, modules, and challenges for demo'

    def handle(self, *args, **options):
        User = get_user_model()
        admin = User.objects.filter(is_superuser=True).first()

        # Free course
        py_cat, _ = Category.objects.get_or_create(name='Python')
        js_cat, _ = Category.objects.get_or_create(name='JavaScript')

        course1, _ = Course.objects.get_or_create(
            title='Python Básico',
            defaults={
                'description': 'Aprenda os fundamentos de Python com exercícios práticos.',
                'storyline': 'Você é um explorador de dados iniciando sua jornada...',
                'is_premium': False,
                'category': py_cat,
                'instructor': admin,
                'image_url': 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=1200',
                'rating': 5,
            },
        )
        m1, _ = Module.objects.get_or_create(course=course1, order=1, defaults={
            'title': 'Introdução ao Python', 'description': 'Primeiros passos com print e tipos.', 'youtube_video_id': 'Y8Tko2YC5hA'
        })
        Challenge.objects.get_or_create(module=m1, defaults={
            'language': 'python',
            'prompt_pt_br': (
                'Exercício: Escreva um programa em Python que receba um número inteiro '
                'e diga se ele é par ou ímpar.'
            ),
            'starter_code': 'n = int(input("Digite um número: ") )\n# seu código aqui\n',
            'solution_explanation': 'Use o operador de módulo (%). Se n % 2 == 0, é par.'
        })

        m2, _ = Module.objects.get_or_create(course=course1, order=2, defaults={
            'title': 'Condicionais', 'description': 'If/elif/else.', 'youtube_video_id': 'rfscVS0vtbw'
        })
        Challenge.objects.get_or_create(module=m2, defaults={
            'language': 'python',
            'prompt_pt_br': 'Escreva uma função que receba um número e retorne "positivo", "negativo" ou "zero".',
            'starter_code': 'def sinal(n):\n    # implemente\n    pass\n',
            'solution_explanation': 'Compare n com 0 usando if/elif/else.'
        })

        # Premium course
        course2, _ = Course.objects.get_or_create(
            title='Python Intermediário',
            defaults={
                'description': 'Aprofunde com funções, listas, e dicionários.',
                'storyline': 'Você avança para desafios mais complexos...',
                'is_premium': True,
                'price_amount': 49.90,
                'category': py_cat,
                'instructor': admin,
                'image_url': 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=1200',
                'rating': 5,
            },
        )
        pm1, _ = Module.objects.get_or_create(course=course2, order=1, defaults={
            'title': 'Funções', 'description': 'Definindo e chamando funções.', 'youtube_video_id': 'gR1wR0Y6lAQ'
        })
        Challenge.objects.get_or_create(module=pm1, defaults={
            'language': 'python',
            'prompt_pt_br': 'Implemente uma função soma(a, b) que retorne a soma de dois números.',
            'starter_code': 'def soma(a, b):\n    # implemente\n    pass\n',
            'solution_explanation': 'Retorne a + b.'
        })

        self.stdout.write(self.style.SUCCESS('Demo data seeded.'))
