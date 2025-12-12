from pathlib import Path

import pytest
from pytest_mock import MockerFixture

from api.run import create_app, db


@pytest.fixture
def use_test_db(mocker: MockerFixture):
    test_images = Path(__file__).parent / 'test_images.db'
    return mocker.patch(
        'api.config.config.LocalConfig.SQLALCHEMY_DATABASE_URI',
        new=f'sqlite:////{test_images}',
    )


@pytest.fixture
def app(use_test_db):
    """
    テスト用のデータベースを作成
    """
    app = create_app()
    app_context = app.app_context()
    app_context.push()
    db.create_all()

    yield app

    db.session.remove()
    db.drop_all()
    app_context.pop()


@pytest.fixture
def client(app):
    """
    テスト用のrequestオブジェクトを作成
    """
    return app.test_client()
