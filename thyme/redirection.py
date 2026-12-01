import tornado.web

class RedirectHandler(tornado.web.RequestHandler):

    def prepare(self):

        if self.request.protocol == 'http':
            host = self.request.host
            if host.lower().startswith('www.'):
                host = host[len('www.'):]
            self.redirect(
                'https://%s%s' % (host, self.request.uri),
                permanent=True,
            )


class WwwRedirectHandler(tornado.web.RequestHandler):
    """301 any request on a www. host to the same path on the bare domain."""

    def prepare(self):
        host = self.request.host[len('www.'):]
        self.redirect(
            'https://%s%s' % (host, self.request.uri),
            permanent=True,
        )


handlers = [
    (r'/.*', RedirectHandler),
]

redirection_application = tornado.web.Application(
    handlers,
)
