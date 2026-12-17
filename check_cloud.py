from streamlit.testing.v1 import AppTest

app = AppTest.from_file('app.py', default_timeout=40).run()
assert not app.exception
app.selectbox[0].set_value(14).run()
app.selectbox[1].set_value('Billing').run()
app.button[0].click().run()
assert 'this session' in app.success[0].value
assert app.session_state['reviews'] == [(14, 'Billing')]
next(field for field in app.number_input if field.label == 'Net seconds saved').set_value(10).run()
assert '$-3,480' in [metric.value for metric in app.metric]
assert not app.exception
print('Standalone review and ROI passed')
