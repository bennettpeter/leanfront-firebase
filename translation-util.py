#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Python script to check, add, remove, amend strings in the translation JSON files
# used by the Angular MythTV webapp
#
# Example usage
#
# check and keep in sync the translation files
#   translation-util.py --check
#
# add new string
#   translation-util.py --add --key="common.test.new" --value="This is a new test string"
#
# remove a string from all translation files
#   translation-util.py --remove --key="common.test.new"
#
# amend an existing string
#   translation-util.py --amend --key="common.test.new" --value="This is an amended test string"
#
# list all the keys and strings for the German language file
#   translation-util.py --listkeys --language=de
#
#
# Required modules: deep-translator flatten-dict setuptools legacy-cgi

import os, sys
import json
from optparse import OptionParser
from deep_translator import MyMemoryTranslator
# from flatten_dict import flatten
# from flatten_dict import unflatten

US_LANG = ('en_US', 'default.json', 'English US')

DEST_LANGS = [
            ('af-ZA',    'af.json',    'Afrikaans'),
            ('cs-CZ',    'cs.json',     'Czech'),
            ('da-DK',    'da.json',     'Danish'),
            ('de-DE',    'de.json',     'German'),
            ('el-GR',    'el.json',     'Greek'),
            ('es-ES',    'es.json',     'Spanish'),
            ('fi-FI',    'fi.json',     'Finnish'),
            ('fr-FR',    'fr.json',     'French'),
            ('it-IT',    'it.json',     'Italian'),
            ('nl-NL',    'nl.json',     'Dutch'),
            ('nb-NO',    'nb.json',     'Norwegian'),
            ('pl-PL',    'pl.json',     'Polish'),
            ('pt-PT',    'pt.json',     'Portuguese'),
            ('sv-SE',    'sv.json',     'Swedish')
        ]

def doCheckTranslations(us_dict, code, filename, desc):
    # open dest language file
    print("\nOpening file for language %s from %s" % (desc, filename))
    try:
        dest_f = open(translation_dir + "/" + filename)
        dest_dict = json.load(dest_f)
        dest_f.close()
    except FileNotFoundError:
        dest_dict = {}

    messages_us = us_dict.get("messages")
    messages_dest = dest_dict.get("messages")
    if messages_dest == None:
        messages_dest = []
    for ix in range(len(messages_us)):
        seq = None
        entry_us = messages_us[ix]
        entry_dest = messages_dest[ix] if ix < len(messages_dest) else {}
        for key, value in entry_us.items():
            destString = entry_dest.get(key)
            # if seq == seqTranslate or isinstance(value, int):
            if isinstance(value, int):
                if ix < len(messages_dest) and key in messages_dest[ix]:
                    oldvalue = messages_dest[ix][key]
                else:
                    oldvalue = None
                # destString = value
                if value != oldvalue:
                    print(" %s: %s -> %s" % (key, oldvalue, value))
                if key == "seq":
                    seq = value
                    if seq != destString and destString != None:
                        print("  Sequence number mismatch: %s -> %s" % (destString, seq))
                        exit(1)
                destString = value
            else:
                if seq == seqTranslate:
                    destString = translate(value, code)
                    print(" '%s' -> '%s'" % (value, destString))
            if ix >= len(messages_dest):
                messages_dest.append({})
            messages_dest[ix][key] = destString
    dest_dict["messages"] = messages_dest   

    # save to destination file
    with open(translation_dir + "/" + filename, mode="w", encoding="utf8") as outfile:
        json.dump(dest_dict, outfile, indent=4, ensure_ascii=False)

def checkTranslations():
    us_code, us_filename, us_desc = US_LANG
    print("Opening source US language %s from %s" % (us_desc, us_filename))
    us_f = open(translation_dir + "/" + us_filename)
    us_dict = json.load(us_f)
    us_f.close()

    # loop through all the language files
    for dest_code, dest_filename, dest_desc in DEST_LANGS:
        doCheckTranslations(us_dict, dest_code, dest_filename, dest_desc)

    print("\nAll languages checked OK")

def translate(src_text, lang):
    result = MyMemoryTranslator(source='en-US', target=lang).translate(src_text)
    return result


def listLanguages():
    print("The listkeys command supports these language codes:-")
    for code,file,name in DEST_LANGS:
        print("    {0:6}  {1}".format(code,name))

if __name__ == '__main__':

    global translation_dir,seqTranslate

    translation_dir = os.path.dirname(os.path.abspath(sys.argv[0])) + '/RemoteConfig/message'

    parser = OptionParser()

    parser.add_option('-t', "--check", action="store_true", default=False,
                      dest="check", help="Check all language files for missing or empty strings and use Google translate on them. Write out the file with strings sorted.")
    parser.add_option('-i', "--listlanguages", action="store_true", default=False,
                      dest="listlangs", help="List all supported languages")
    parser.add_option('-d','--datadir', metavar="DIR", default=None,
                      dest="datadir", help=("The location of the JSON language files. [default: '" + translation_dir + "']"))
    parser.add_option('-s','--seq', metavar="SEQ", default=None, type="int",
                      dest="seqTranslate", help=("The sequence number of the message to be translated."))
    # parser.add_option('-s','--subdir', default="default",
    #                   dest="subdir", help=("Subdirectory. [default: 'default']"))

    # If no option is supplied go to help
    if len(sys.argv) == 1:
        sys.argv.append("-h")

    opts, args = parser.parse_args()

    if opts.datadir:
        translation_dir = opts.datadir
    seqTranslate = opts.seqTranslate
    # if opts.subdir:
    #     translation_dir = translation_dir + "/" + opts.subdir
    print("Using translation directory '%s'" % translation_dir)
    if opts.listlangs:
        listLanguages()
        sys.exit(0)
    elif opts.check:
        checkTranslations()
        sys.exit(0)

    sys.exit(0)
