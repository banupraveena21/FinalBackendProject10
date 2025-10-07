from django import forms

class CheckoutForm(forms.Form):
    address = forms.CharField(widget=forms.Textarea)
    payment_method = forms.ChoiceField(choices=[('CARD', 'Card'), ('COD', 'Cash on Delivery')])
    # add card fields, etc.
