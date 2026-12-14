from pathlib import Path
p = Path("ULTRON_Android_Project/app/src/main/java/com/ultron/assistant/MainActivity.kt")
s = p.read_text()
s = s.replace('    private val micRequest = 42\n', '''    private val micRequest = 42
    private var selectedLocale: Locale = Locale("mr", "IN")
    private var selectedLanguageCode: String = "mr-IN"
''')
s = s.replace('''        layout.addView(text("मराठी • हिंदी • English", 15f, cyan))
        layout.addView(text("◉", 76f, cyan, true))
''', '''        layout.addView(text("मराठी • हिंदी • English", 15f, cyan))
        val languageRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        fun languageButton(label: String, code: String, locale: Locale) = Button(this).apply {
            text = label
            textSize = 12f
            setOnClickListener {
                selectedLanguageCode = code
                selectedLocale = locale
                status.text = "भाषा निवडली: $label"
                tts?.language = locale
            }
        }
        languageRow.addView(languageButton("मराठी", "mr-IN", Locale("mr", "IN")))
        languageRow.addView(languageButton("हिंदी", "hi-IN", Locale("hi", "IN")))
        languageRow.addView(languageButton("English", "en-IN", Locale("en", "IN")))
        layout.addView(languageRow)
        layout.addView(text("◉", 76f, cyan, true))
''')
s = s.replace('''            override fun onError(error: Int) {
                status.text = "Voice error: $error • पुन्हा प्रयत्न करा"
            }
''', '''            override fun onError(error: Int) {
                status.text = when (error) {
                    SpeechRecognizer.ERROR_NO_MATCH -> "आवाज स्पष्ट समजला नाही. जवळून आणि स्पष्ट बोला, किंवा भाषा बदला."
                    SpeechRecognizer.ERROR_SPEECH_TIMEOUT -> "आवाज ऐकू आला नाही. पुन्हा बोला."
                    SpeechRecognizer.ERROR_AUDIO -> "Microphone मध्ये अडचण आहे. पुन्हा प्रयत्न करा."
                    SpeechRecognizer.ERROR_NETWORK, SpeechRecognizer.ERROR_NETWORK_TIMEOUT -> "Speech service साठी Internet तपासा."
                    SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS -> "Microphone permission आवश्यक आहे."
                    SpeechRecognizer.ERROR_RECOGNIZER_BUSY -> "Voice service व्यस्त आहे. काही क्षणांनी पुन्हा प्रयत्न करा."
                    else -> "Voice error $error. पुन्हा प्रयत्न करा."
                }
            }
''')
s = s.replace('putExtra(RecognizerIntent.EXTRA_LANGUAGE, "mr-IN")', 'putExtra(RecognizerIntent.EXTRA_LANGUAGE, selectedLanguageCode)')
s = s.replace('putExtra(RecognizerIntent.EXTRA_LANGUAGE_PREFERENCE, "mr-IN")', 'putExtra(RecognizerIntent.EXTRA_LANGUAGE_PREFERENCE, selectedLanguageCode)')
s = s.replace('engine.setLanguage(Locale("mr", "IN"))', 'engine.setLanguage(selectedLocale)')
s = s.replace('tts?.language = Locale("mr", "IN")', 'tts?.language = selectedLocale')
p.write_text(s)
