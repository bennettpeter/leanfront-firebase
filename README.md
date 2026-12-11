# Firebase setup for leanfront

## Message format

Messages to be sent to all users have the following format in default.json.

This is an array 

- seq: must always increase. Once the user selectes "Do not show again" all numbers below this are suppressed.
- tvstrt and tvend: Build number range for TV version that will show the message. Zero to prevent diaplya on TV systems
- mobstrt and mobend: Build number range for mobile version that will show the message. Zero to prevent display on mobile systems.
- msg: Message text

```
{
  "messages": [
    {
      "seq": 6,
      "tvstrt": 1708,
      "tvend": 1708,
      "mobstrt": 0,
      "mobend": 0,
      "msg": "If you have a problem with a change in program sorting, please check the new Multi-Title options in Settings."
    },
    {
        ... next message
    }
  ]
}
```

Once a message is old news it can be removed and replaced with new messages as appropriate.

### Adding a message

To add a message, first decide if the prior messages should be removed.

If keeping the prior messages:

- Add an entry to the array in default.json. Make sure the next entry gets the next sequence number.
- Translate using this command, that will update all the language files, where xxx is the sequence number of the new message:

        ./translation-util.py -t -s xxx
- Get the latest template from firebase:

        firebase remoteconfig:get -o remoteconfig.template.json
- Update the template

        ./update-template.py
- Deploy the update

        firebase deploy --only remoteconfig

If deleting the prior messages:

- Remove the prior messages from default.json, making sure the new message has a sequence number higher than the previous ones did.
- Delete the translation files.
- Proceed as above.

If keeping some but not all prior messages:

- Proceed as with "deleting the prior messages", keeping some messages making sure the prior messages you want kept are in the default.json with their same sequence numbers as before.
- After deleting all translation files, perform the translation utility with each message number that is being retained.

## Configuration Format

Default config values can be updated. This only affects uswers who have left a configuration item at its default. Items that have been changed are not affected. A name without a value will nullify a prior configuration default update for that item and set the deafult to whatever value is defined in the apk package.


```
{
  "settings": [
    {
      "name": "pref_color_card_dflt"
    },
    {
      "name": "pref_color_search_bn",
      "value": "#99692c"
    }
  ]
}
```