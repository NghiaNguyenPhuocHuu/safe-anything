await session.get(request.args['url'])
await session.post(request.form['url'])
await session.get('https://example.com')
