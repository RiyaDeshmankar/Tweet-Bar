from django.shortcuts import render
from django.http import HttpResponseForbidden
from. models import Tweet
from. forms import TweetForm, UserRegistrationForm
from django.shortcuts import get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
# adding decorator adds extra behavior to a view function—like checking 
# if a user is logged in, restricting access, or caching results.
from django.contrib.auth import login

# displays homepage
def index(req): 
    return render(req,'index.html')

# shows all tweets from database
def tweet_list(request): 
    tweets=Tweet.objects.all().order_by('-created_at') 
    # order_by('-created_at') means ordering them in desc form
    return render(request, 'tweet_list.html',{'tweets':tweets})
    # passing the tweets in tweet_list.html for display

@login_required #decorator
# lets users create a tweet
def tweet_create(request): 
    if request.method=="POST": # if request is a POST
        form=TweetForm(request.POST, request.FILES) # form is created captures both text & file uploads
        if form.is_valid(): # checks built in validation rules
            tweet= form.save(commit=False) # creates Tweet obj, doesnt save it
            tweet.user= request.user # assigning the author his tweet
            tweet.save() # commits to database
            return redirect('tweet_list')
    else: # user made a GET req
        form=TweetForm() # creating empty tweet form in case user wants to write
        return render(request,'tweet_form.html',{'form': form})

@login_required #decorator
# edits the tweet    
def tweet_edit(request, tweet_id ):
    tweet=get_object_or_404(Tweet, pk=tweet_id, user=request.user)# tweet_id fetches tweet by its id
    #get_object_or_404: if tweet not founnd returns error 404(prevents users to edit others tweet)
    if tweet.user != request.user:
        return HttpResponseForbidden("You are not allowed to edit this tweet.")
    
    if request.method=="POST":
        form=TweetForm(request.POST, request.FILES, instance=tweet)
        #request.POST- contains updated data,instance=tweet tells that no new tweet is created just updated
        
        # to save form
        if form.is_valid(): 
            tweet= form.save(commit=False)
            tweet.user= request.user 
            tweet.save()
            return redirect('tweet_list')
    else:
        form=TweetForm(instance=tweet)
    return render(request,'tweet_form.html',{'form': form})

@login_required #decorator  
# deletes  tweet
def tweet_delete(req, tweet_id):
    tweet= get_object_or_404(Tweet, pk=tweet_id, user= req.user)# ensures tweet exists and belongs to user
    # if tweet.user != req.user:
    #     return HttpResponseForbidden("You are not allowed to delete this tweet.")

    if req.method=='POST': # confirms deletion
        tweet.delete()
        return redirect('tweet_list')
    return render(req, 'tweet_confirm_delete.html',{'tweet': tweet})

def register(req):
    if req.method=="POST":
        form= UserRegistrationForm(req.POST)
        if form.is_valid(): 
            user= form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(req,user)
            return redirect('tweet_list')
        else:
             return render(req, 'registration/register.html', {'form': form})
    else:
        form= UserRegistrationForm()
    return render(req, 'registration/register.html',{'form': form})
