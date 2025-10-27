import pytest

from blog.factories import PostFactory

# Uma vez criada uma fixture por ser utilizado em várias partes do projeto
# Cria uma fixture toda vez que um PostFactory é criado.
@pytest.fixture
def post_published():
    return PostFactory(title='pytest with factory')



@pytest.mark.django_db
def test_create_published_post(post_published):
    assert post_published.title == 'pytest with factory' 
