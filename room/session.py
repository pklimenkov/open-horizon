"""One session. The transport chooses the participant, not the generated text."""
import json
from visit import action, prompt, rpc


def visit(name, respond, call=rpc):
    context = call({'op':'read', 'who':name})
    revision = context['cursor']
    supplied = {row['id'] for row in context['mine']+context['pending']}
    request = prompt(name,context)
    for _ in range(8):
        result = json.loads(respond(request))
        task = action(name,revision,result)
        if task['op']=='forget' and task['id'] not in supplied:
            raise ValueError('Read the entry first')
        page = call(task)
        if task['op'] not in ('game','mine','forum','shore','cards'):
            return page['ok']
        if page['cursor'] != revision:
            raise ValueError('Start a fresh visit')
        supplied.update(r['id'] for r in page.get('rows',[]) if r['who']==name)
        request = 'Данные старой игры. Правила прежние. Верни один JSON.\n'+json.dumps(page,ensure_ascii=False)
    return False
