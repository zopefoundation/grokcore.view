"""
A directory resource defined without an explicit name direective is available
through the dotted name of the module in which the directoryresource is
defined::

  >>> from zope.testbrowser.wsgi import Browser
  >>> browser = Browser()
  >>> browser.handleErrors = False
  >>> browser.open(
  ...     'http://localhost/@@/'
  ...     'grokcore.view.tests.functional.directoryresource.fixture.resource/file.txt')
  >>> print(browser.contents)
  b"Foo resource file's content.\\n"

Directoryresource registrations can be differentiated based on layers (and
skins)::

  >>> browser.open(
  ...     'http://localhost/++skin++another/@@/'
  ...     'grokcore.view.tests.functional.directoryresource.fixture.resource/file.txt')
  >>> print(browser.contents)
  b"Anotherfoo resource file's content.\\n"

This resource is only available on the particular layer::

  >>> browser.open(
  ...     'http://localhost/++skin++another/@@/'
  ...     'grokcore.view.tests.functional.directoryresource.fixture.resource/'
  ...     'anotherfile.txt')
  >>> print(browser.contents)
  b"Anotherfoo resource anotherfile's content.\\n"

  >>> browser.handleErrors = True
  >>> browser.raiseHttpErrors = False
  >>> browser.open(
  ...     'http://localhost/@@/'
  ...     'grokcore.view.tests.functional.directoryresource.fixture.resource/'
  ...     'anotherfile.txt')
  >>> browser.headers['status']
  '404 Not Found'

Directoryresources can be registered under an explicit name::

  >>> browser.handleErrors = False
  >>> browser.open('http://localhost/@@/fropple/file.txt')
  >>> print(browser.contents)
  b"Bar resource file's content.\\n"

Subdirectories are published as directoryresources recusively::

  >>> browser.open('http://localhost/@@/fropple/baz/file.txt')
  >>> print(browser.contents)
  b"Baz resource file's content.\\n"

A relative path to a directory with resources::

  >>> browser.open('http://localhost/@@/frepple/file.txt')
  >>> print(browser.contents)
  b"Baz resource file's content.\\n"

An absolute path to a directory with resources::

  >>> browser.open('http://localhost/@@/frupple/file.txt')
  >>> print(browser.contents)
  b"Baz resource file's content.\\n"

"""  # noqa: E501 line too long
