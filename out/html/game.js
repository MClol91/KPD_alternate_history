(function() {
  var game;
  var ui;

  var DateOptions = {hour: 'numeric',
                 minute: 'numeric',
                 second: 'numeric',
                 year: 'numeric',
                 month: 'short',
                 day: 'numeric' };

  var main = function(dendryUI) {
    ui = dendryUI;
    game = ui.game;

    // Add your custom code here.
  };

  var TITLE = "KPD: Eine alternative Geschichte" + '_' + "McLol";

  // the url is a link to game.json
  // test url: https://aucchen.github.io/social_democracy_mods/v0.1.json
  // TODO; 
  window.loadMod = function(url) {
      ui.loadGame(url);
  };

  // =========================================================================
  // DE / EN Sprachumschaltung (lädt game.json bzw. game-en.json dynamisch nach)
  // =========================================================================
  window.loadGerman = function() {
      ui.loadGame('game.json');
      dendryUI.language = "de";
      document.documentElement.lang = "de";
      localStorage['kpd_language'] = "de";
      window.pinnedCardsDescription = "Beraterkarten – Aktionen sind nur alle 5 Monate nutzbar.";
      document.title = "KPD: Eine alternative Geschichte (1928–1934)";
      var text_label_map_ids = {
          'game-title': "KPD: Eine alternative Geschichte",
          'game-inspiration': 'Fork von „Social Democracy: An Alternate History“ – made by Autumn Chen',
          // top-level
          'main_tab': "Status",
          'politics_tab': "Politik",
          'paramilitary_tab': "Wehr",
          'poll_tab': "Wahlen",
          'stats-link': "Archiv",
          'save-link': "Speichern/Laden",
          'options-link': "Einstellungen",
          'restart-link': "↺ Neustart",
          'music-quick-link': "♫ Musik",
          'lang-quick-link': "EN",
          'donate-link': "☕ Spenden",
          // options
          "currently_playing_text": "Momentan spielt:",
          "language_text": "Sprache (startet Spiel neu):",
          "music_header_text": "Musik",
          "next_song_text": "Nächstes Lied",
          "settings_text": "Einstellungen",
          "backgrounds_text": "Hintergründe:",
          "event_images_text": "Ereignisbilder:",
          "animations_text": "Animationen:",
          "music_text": "Musik:",
          "color_scheme_text": "Farbschema:",
          "light_mode_label": "Hell",
          "dark_mode_label": "Dunkel",
          "font_size_text": "Schriftgröße:",
          "decrease_font_button": "- verkleinern",
          "increase_font_button": "+ vergrößern",
          // save/load menu
          "import_save_label": "Speicherstand importieren:",
          // Die PARTEI Easter Egg
          "partei_ee_title": "EILMELDUNG: DIE PARTEI!",
          "partei_ee_text": "Inhalte überwinden – 100 % + X! Wählt Die PARTEI, denn sie ist sehr gut.",
          "partei_ee_close": "Schließen (sehr gut)"
      };
      var authorElDe = document.getElementById('game-author-lol');
      if (authorElDe) authorElDe.title = "Klicken für eine sehr gute Nachricht";
      var musicTitlesDe = {'kpd_rew_btn':'-10s zurückspulen','kpd_play_btn':'Play / Pause','kpd_fwd_btn':'+10s vorspulen','kpd_next_btn':'Nächstes Lied','kpd_vol_slider':'Lautstärke','kpd_seek_slider':'Spulen'};
      for (var mk in musicTitlesDe) { var mel = document.getElementById(mk); if (mel) mel.title = musicTitlesDe[mk]; }
      var text_label_map_classes = {
          "delete_button": "Löschen",
          "export_button": "Exportieren",
          "load_button": "Laden",
          "label_on": "An",
          "label_off": "Aus",
          "close_button": "Schließen"
      };
      for (var elementId in text_label_map_ids) {
          var el = document.getElementById(elementId);
          if (el) el.textContent = text_label_map_ids[elementId];
      }
      for (var className in text_label_map_classes) {
          for (var element of document.getElementsByClassName(className)) {
              element.textContent = text_label_map_classes[className];
          }
      }
      if ($('#german')[0]) $('#german')[0].checked = true;
  };

  window.loadEnglish = function() {
      ui.loadGame('game-en.json');
      dendryUI.language = "en";
      document.documentElement.lang = "en";
      localStorage['kpd_language'] = "en";
      window.pinnedCardsDescription = "Advisor cards – actions are only usable once per 5 months.";
      document.title = "KPD: An Alternate History (1928–1934)";
      var text_label_map_ids = {
          'game-title': "KPD: An Alternate History",
          'game-inspiration': 'Fork of "Social Democracy: An Alternate History" – made by Autumn Chen',
          // top-level
          'main_tab': "Status",
          'politics_tab': "Politics",
          'paramilitary_tab': "Defense",
          'poll_tab': "Polls",
          'stats-link': "Archive",
          'save-link': "Save/Load",
          'options-link': "Options",
          'restart-link': "↺ Restart",
          'music-quick-link': "♫ Music",
          'lang-quick-link': "DE",
          'donate-link': "☕ Donate",
          // options
          "currently_playing_text": "Currently playing:",
          "language_text": "Language (will restart game):",
          "music_header_text": "Music",
          "next_song_text": "Next song",
          "settings_text": "Settings",
          "backgrounds_text": "Backgrounds:",
          "event_images_text": "Event images:",
          "animations_text": "Animations:",
          "music_text": "Music:",
          "color_scheme_text": "Color scheme:",
          "light_mode_label": "Light mode",
          "dark_mode_label": "Dark mode",
          "font_size_text": "Font size:",
          "decrease_font_button": "- decrease",
          "increase_font_button": "+ increase",
          // save/load menu
          "import_save_label": "Import save file:",
          // Die PARTEI Easter Egg
          "partei_ee_title": "BREAKING NEWS: DIE PARTEI!",
          "partei_ee_text": "Overcome content – 100% + X! Vote Die PARTEI, for it is very good.",
          "partei_ee_close": "Close (very good)"
      };
      var authorElEn = document.getElementById('game-author-lol');
      if (authorElEn) authorElEn.title = "Click for a very good message";
      var musicTitlesEn = {'kpd_rew_btn':'Rewind -10s','kpd_play_btn':'Play / Pause','kpd_fwd_btn':'Forward +10s','kpd_next_btn':'Next track','kpd_vol_slider':'Volume','kpd_seek_slider':'Seek'};
      for (var mk in musicTitlesEn) { var mel = document.getElementById(mk); if (mel) mel.title = musicTitlesEn[mk]; }
      var text_label_map_classes = {
          "delete_button": "Delete",
          "export_button": "Export",
          "load_button": "Load",
          "label_on": "On",
          "label_off": "Off",
          "close_button": "Close"
      };
      for (var elementId in text_label_map_ids) {
          var el = document.getElementById(elementId);
          if (el) el.textContent = text_label_map_ids[elementId];
      }
      for (var className in text_label_map_classes) {
          for (var element of document.getElementsByClassName(className)) {
              element.textContent = text_label_map_classes[className];
          }
      }
      if ($('#english')[0]) $('#english')[0].checked = true;
  };

  window.toggleLanguage = function() {
      if (window.dendryUI && window.dendryUI.language == "en") {
          window.loadGerman();
      } else {
          window.loadEnglish();
      }
  };

  window.restartGame = function() {
      var isEn = (window.dendryUI && window.dendryUI.language == "en");
      var msg = isEn
          ? "Really restart the game? Unsaved progress will be lost."
          : "Spiel wirklich neu starten? Ungespeicherter Fortschritt geht verloren.";
      if (!window.confirm(msg)) return;
      window.changeTab('status', 'main_tab');
      if (window.dendryUI) {
          window.dendryUI.loadGame(isEn ? 'game-en.json' : 'game.json');
      }
  };

  // save/load buttons
  window.updateSaveButtons = function() {
      if (window.dendryUI.language && window.dendryUI.language == "de") {
          for (var element of document.getElementsByClassName("save_button")) {
              if (element.textContent == "Save") {
                  element.textContent = "Speichern";
              } else if (element.textContent == "Load") {
                  element.textContent = "Laden";
              }
          } 
      }
      else {
          for (var element of document.getElementsByClassName("save_button")) {
              if (element.textContent == "Speichern") {
                  element.textContent = "Save";
              } else if (element.textContent == "Laden") {
                  element.textContent = "Load";
              }
          }
      }
  };

  window.onSave = function() {
      window.updateSaveButtons();
  };

  window.onPopulateSaveSlots = function() {
      window.updateSaveButtons();
  };

  window.showStats = function() {
    if (window.dendryUI.dendryEngine.state.sceneId.startsWith('library')) {
        window.dendryUI.dendryEngine.goToScene('backSpecialScene');
    } else {
        window.dendryUI.dendryEngine.goToScene('library');
    }
  };

  window.showMods = function() {
    window.hideOptions();
    if (window.dendryUI.dendryEngine.state.sceneId.startsWith('mod_loader')) {
        window.dendryUI.dendryEngine.goToScene('backSpecialScene');
    } else {
        window.dendryUI.dendryEngine.goToScene('mod_loader');
    }
  };

  // =========================================================================
  // KPD-Musikplayer (Play/Pause, Track-Auswahl, Vor-/Zurückspulen, Lautstärke)
  // =========================================================================
  var KPD_PLAYLIST = 'shuffle music/kpd/Warszawianka_1928.mp3 music/kpd/Zur_Sonne_zur_Freiheit_1928.mp3 music/kpd/Arbeiter_von_Wien.mp3 music/kpd/Internationale_de.ogg music/kpd/A_las_barricadas.ogg';
  var KPD_SONG_TITLES = {
      'Internationale_de.ogg': 'Die Internationale (Deutsch)',
      'Warszawianka_1928.mp3': 'Warszawianka (1928)',
      'Zur_Sonne_zur_Freiheit_1928.mp3': 'Brüder, zur Sonne, zur Freiheit (1928)',
      'Arbeiter_von_Wien.mp3': 'Die Arbeiter von Wien',
      'A_las_barricadas.ogg': 'A las barricadas (Instrumental)'
  };

  function formatAudioTime(sec) {
      if (!sec || !isFinite(sec) || sec < 0) return '0:00';
      var m = Math.floor(sec / 60);
      var s = Math.floor(sec % 60);
      return m + ':' + (s < 10 ? '0' + s : s);
  }

  window.updateAudioProgressUI = function(audioEl) {
      if (!audioEl) return;
      var seek = document.getElementById('kpd_seek_slider');
      var disp = document.getElementById('kpd_time_disp');
      var cur = audioEl.currentTime || 0;
      var dur = (audioEl.duration && isFinite(audioEl.duration)) ? audioEl.duration : 0;
      if (seek) {
          seek.value = dur > 0 ? Math.round((cur / dur) * 100) : 0;
      }
      if (disp) {
          disp.textContent = formatAudioTime(cur) + ' / ' + formatAudioTime(dur);
      }
  };

  window.bindAudioProgress = function(audioEl) {
      if (!audioEl || audioEl._kpdBound) return;
      audioEl._kpdBound = true;
      audioEl.addEventListener('timeupdate', function() { window.updateAudioProgressUI(audioEl); });
      audioEl.addEventListener('loadedmetadata', function() { window.updateAudioProgressUI(audioEl); });
  };

  window.seekAudio = function(deltaSeconds) {
      if (!window.dendryUI) return;
      if (!window.dendryUI.currentAudio) {
          var sel = document.getElementById('kpd_track_select');
          window.selectSong(sel ? sel.value : 'music/kpd/Warszawianka_1928.mp3');
          return;
      }
      var a = window.dendryUI.currentAudio;
      window.bindAudioProgress(a);
      var dur = (a.duration && isFinite(a.duration)) ? a.duration : 9999;
      var target = Math.max(0, Math.min(dur, (a.currentTime || 0) + deltaSeconds));
      a.currentTime = target;
      window.updateAudioProgressUI(a);
  };

  window.seekToPercent = function(pct) {
      if (!window.dendryUI || !window.dendryUI.currentAudio) return;
      var a = window.dendryUI.currentAudio;
      if (a.duration && isFinite(a.duration)) {
          a.currentTime = (pct / 100) * a.duration;
          window.updateAudioProgressUI(a);
      }
  };

  window.updateAudio = function(song) {
      var now_playing = document.getElementById('currently_playing');
      var s = song || (window.dendryUI && window.dendryUI.currentAudioURL) || '';
      if (now_playing) {
          if (s) {
              var a = s.split('/');
              var fname = a[a.length-1];
              now_playing.textContent = KPD_SONG_TITLES[fname] || fname;
          } else {
              now_playing.textContent = '';
          }
      }
      var sel = document.getElementById('kpd_track_select');
      if (sel && s) {
          for (var i = 0; i < sel.options.length; i++) {
              if (sel.options[i].value === s) {
                  sel.value = s;
                  break;
              }
          }
      }
      var playBtn = document.getElementById('kpd_play_btn');
      if (playBtn && window.dendryUI && window.dendryUI.currentAudio) {
          window.bindAudioProgress(window.dendryUI.currentAudio);
          playBtn.textContent = window.dendryUI.currentAudio.paused ? '▶' : '⏸';
      }
  };

  window.selectSong = function(url) {
      if (!window.dendryUI || !url) return;
      if (!window.dendryUI.audioPlaylist || window.dendryUI.audioPlaylist.length === 0) {
          window.dendryUI.audioPlaylist = [
              'music/kpd/Warszawianka_1928.mp3',
              'music/kpd/Zur_Sonne_zur_Freiheit_1928.mp3',
              'music/kpd/Arbeiter_von_Wien.mp3',
              'music/kpd/Internationale_de.ogg',
              'music/kpd/A_las_barricadas.ogg'
          ];
      }
      if (!window.dendryUI.currentAudio) {
          var domAudio = document.getElementById('kpd_audio_el');
          window.dendryUI.currentAudio = domAudio || new Audio(url);
      }
      window.bindAudioProgress(window.dendryUI.currentAudio);
      window.dendryUI.disable_audio = false;
      window.dendryUI.currentAudio.src = url;
      window.dendryUI.currentAudio.volume = (window.dendryUI.volume !== undefined) ? window.dendryUI.volume : 0.7;
      window.dendryUI.currentAudioURL = url;
      var p = window.dendryUI.currentAudio.play();
      if (p && p.catch) { p.catch(function() {}); }
      window.updateAudio(url);
      var playBtn = document.getElementById('kpd_play_btn');
      if (playBtn) playBtn.textContent = '⏸';
  };

  // sets the volume
  window.setVolume = function(volume) {
      if (window.dendryUI) {
          window.dendryUI.volume = volume/100;
          if (window.dendryUI.currentAudio) {
              window.dendryUI.currentAudio.volume = volume/100;
          }
      }
      var v1 = document.getElementById('volume');
      var v2 = document.getElementById('kpd_vol_slider');
      if (v1 && v1.value != volume) v1.value = volume;
      if (v2 && v2.value != volume) v2.value = volume;
  };

  // go to the next song
  window.shuffle = function() {
      if (!window.dendryUI) return;
      if (!window.dendryUI.currentAudio) {
          window.dendryUI.audio(KPD_PLAYLIST);
          return;
      }
      var pl = window.dendryUI.audioPlaylist;
      if (pl && pl.length > 1) {
          var cur = window.dendryUI.currentAudioURL;
          var candidates = pl.filter(function(x) { return x !== cur; });
          var nextSong = candidates[Math.floor(Math.random() * candidates.length)];
          window.selectSong(nextSong);
      } else {
          window.dendryUI.currentAudio.currentTime = 9999;
      }
  };

  // toggles pause or play of music
  window.togglePausePlay = function() {
      if (!window.dendryUI) return;
      if (!window.dendryUI.currentAudio) {
          var sel = document.getElementById('kpd_track_select');
          window.selectSong(sel ? sel.value : 'music/kpd/Warszawianka_1928.mp3');
          return;
      }
      var playBtn = document.getElementById('kpd_play_btn');
      if (window.dendryUI.currentAudio.paused) {
        window.dendryUI.currentAudio.volume = (window.dendryUI.volume !== undefined) ? window.dendryUI.volume : 0.7;
        var p = window.dendryUI.currentAudio.play();
        if (p && p.catch) { p.catch(function() {}); }
        document.getElementById('pause-button-image').style.display = "inline";
        document.getElementById('play-button-image').style.display = "none";
        document.getElementById('pause-button-text').textContent = "Pause";
        if (playBtn) playBtn.textContent = '⏸';
      } else {
        window.dendryUI.currentAudio.pause();
        document.getElementById('play-button-image').style.display = "inline";
        document.getElementById('pause-button-image').style.display = "none";
        document.getElementById('pause-button-text').textContent = "Play";
        if (playBtn) playBtn.textContent = '▶';
      }
  };
  
  window.showOptions = function() {
      var save_element = document.getElementById('options');
      window.populateOptions();
      window.updateAudio();
      save_element.style.display = "block";
      if (!save_element.onclick) {
          save_element.onclick = function(evt) {
              var target = evt.target;
              var save_element = document.getElementById('options');
              if (target == save_element) {
                  window.hideOptions();
              }
          };
      }
  };

  window.hideOptions = function() {
      var save_element = document.getElementById('options');
      save_element.style.display = "none";
  };

  window.disableBg = function() {
      window.dendryUI.disable_bg = true;
      document.body.style.backgroundImage = 'none';
      window.dendryUI.saveSettings();
  };

  window.enableBg = function() {
      window.dendryUI.disable_bg = false;
      window.dendryUI.setBg(window.dendryUI.dendryEngine.state.bg);
      window.dendryUI.saveSettings();
  };

  window.disableAnimate = function() {
      window.dendryUI.animate = false;
      window.dendryUI.saveSettings();
  };

  window.enableAnimate = function() {
      window.dendryUI.animate = true;
      window.dendryUI.saveSettings();
  };

  window.disableAnimateBg = function() {
      window.dendryUI.animate_bg = false;
      window.dendryUI.saveSettings();
  };

  window.enableAnimateBg = function() {
      window.dendryUI.animate_bg = true;
      window.dendryUI.saveSettings();
  };

  window.disableAudio = function() {
      window.dendryUI.toggle_audio(false);
      window.dendryUI.saveSettings();
  };

  window.enableAudio = function() {
      window.dendryUI.toggle_audio(true);
      if (!window.dendryUI.currentAudio) {
          window.dendryUI.audio(KPD_PLAYLIST);
      }
      window.dendryUI.saveSettings();
  };

  window.enableImages = function() {
      window.dendryUI.show_portraits = true;
      window.dendryUI.saveSettings();
  };

  window.disableImages = function() {
      window.dendryUI.show_portraits = false;
      window.dendryUI.saveSettings();
  };

  window.enableLightMode = function() {
      window.dendryUI.dark_mode = false;
      document.body.classList.remove('dark-mode');
      window.dendryUI.saveSettings();
  };
  window.enableDarkMode = function() {
      window.dendryUI.dark_mode = true;
      document.body.classList.add('dark-mode');
      window.dendryUI.saveSettings();
  };

  // populates the checkboxes in the options view
  window.populateOptions = function() {
    var disable_bg = window.dendryUI.disable_bg;
    var animate = window.dendryUI.animate;
    var disable_audio = window.dendryUI.disable_audio;
    var show_portraits = window.dendryUI.show_portraits;
    if (disable_bg) {
        $('#backgrounds_no')[0].checked = true;
    } else {
        $('#backgrounds_yes')[0].checked = true;
    }
    if (animate) {
        $('#animate_yes')[0].checked = true;
    } else {
        $('#animate_no')[0].checked = true;
    }
    if (disable_audio) {
        $('#audio_no')[0].checked = true;
    } else {
        $('#audio_yes')[0].checked = true;
    }
    if (show_portraits) {
        $('#images_yes')[0].checked = true;
    } else {
        $('#images_no')[0].checked = true;
    }
    if (window.dendryUI.dark_mode) {
        $('#dark_mode')[0].checked = true;
    } else {
        $('#light_mode')[0].checked = true;
    }
    if (window.dendryUI.language && window.dendryUI.language == "en") {
        $('#english')[0].checked = true;
    } else {
        $('#german')[0].checked = true;
    }
  };

  
  // This function allows you to modify the text before it's displayed.
  // E.g. wrapping chat-like messages in spans.
  window.displayText = function(text) {
      return text;
  };

  // This function allows you to do something in response to signals.
  window.handleSignal = function(signal, event, scene_id) {
  };
  
  // This function runs on a new page. Right now, this auto-saves.
  window.onNewPage = function() {
    var scene = window.dendryUI.dendryEngine.state.sceneId;
    if (scene != 'root' && !window.justLoaded) {
        window.dendryUI.autosave();
    }
    if (window.justLoaded) {
        window.justLoaded = false;
    }
  };

  // TODO: have some code for tabbed sidebar browsing.
  window.updateSidebar = function() {
      $('#qualities').empty();
      var scene = dendryUI.game.scenes[window.statusTab];
      dendryUI.dendryEngine._runActions(scene.onArrival);
      var displayContent = dendryUI.dendryEngine._makeDisplayContent(scene.content, true);
      $('#qualities').append(dendryUI.contentToHTML.convert(displayContent));
  };

  window.changeTab = function(newTab, tabId) {
      if (tabId == 'poll_tab' && dendryUI.dendryEngine.state.qualities.historical_mode) {
          window.alert(dendryUI.language === 'en' ? 'Polls are not available in historical mode.' : 'Umfragen sind im Historischen Modus deaktiviert.');
          return;
      }
      var tabButton = document.getElementById(tabId);
      var tabButtons = document.getElementsByClassName('tab_button');
      for (i = 0; i < tabButtons.length; i++) {
        tabButtons[i].className = tabButtons[i].className.replace(' active', '');
      }
      tabButton.className += ' active';
      window.statusTab = newTab;
      window.updateSidebar();
  };

  window.onDisplayContent = function() {
      window.updateSidebar();
  };

  /*
   * This function copied from the code for Infinite Space Battle Simulator
   *
   * quality - a number between max and min
   * qualityName - the name of the quality
   * max and min - numbers
   * colors - if true/1, will use some color scheme - green to yellow to red for high to low
   * */
  window.generateBar = function(quality, qualityName, max, min, colors) {
      var bar = document.createElement('div');
      bar.className = 'bar';
      var value = document.createElement('div');
      value.className = 'barValue';
      var width = (quality - min)/(max - min);
      if (width > 1) {
          width = 1;
      } else if (width < 0) {
          width = 0;
      }
      value.style.width = Math.round(width*100) + '%';
      if (colors) {
          value.style.backgroundColor = window.probToColor(width*100);
      }
      bar.textContent = qualityName + ': ' + quality;
      if (colors) {
          bar.textContent += '/' + max;
      }
      bar.appendChild(value);
      return bar;
  };


  window.justLoaded = true;
  window.statusTab = "status";
  window.dendryModifyUI = main;
  console.log("Modifying stats: see dendryUI.dendryEngine.state.qualities");

  window.increaseFontSize = function() {
        window.dendryUI.font_size += 0.1;
        var fs = window.dendryUI.font_size;
        var sidebar_fs = fs - 0.1;
        document.getElementById("content").setAttribute("style", "font-size: " + fs + "em;");
        document.getElementById("stats_sidebar").setAttribute("style", "font-size: " + sidebar_fs + "em;");
        document.getElementById('font_size_value').textContent = (window.dendryUI.font_size || 1.1).toFixed(1) + "em";
        window.dendryUI.saveSettings();
  }

  window.decreaseFontSize = function() {
        window.dendryUI.font_size -= 0.1;
        var fs = window.dendryUI.font_size;
        var sidebar_fs = fs - 0.1;
        document.getElementById("content").setAttribute("style", "font-size: " + fs + "em;");
        document.getElementById("stats_sidebar").setAttribute("style", "font-size: " + sidebar_fs + "em;");
        document.getElementById('font_size_value').textContent = (window.dendryUI.font_size || 1.1).toFixed(1) + "em";
        window.dendryUI.saveSettings();
  }

  // =========================================================================
  // Die PARTEI Easter Egg (rein kosmetisch, per Klick auf McLol oder "sehrgut")
  // =========================================================================
  window.showParteiEasterEgg = function() {
      var el = document.getElementById('partei_easteregg_overlay');
      if (el) el.style.display = 'block';
  };
  window.hideParteiEasterEgg = function() {
      var el = document.getElementById('partei_easteregg_overlay');
      if (el) el.style.display = 'none';
  };
  (function() {
      var secretBuf = '';
      document.addEventListener('keydown', function(e) {
          var tag = e.target && e.target.tagName ? e.target.tagName.toLowerCase() : '';
          if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
          if (e.key && e.key.length === 1) {
              secretBuf = (secretBuf + e.key.toLowerCase()).slice(-7);
              if (secretBuf === 'sehrgut') {
                  window.showParteiEasterEgg();
                  secretBuf = '';
              }
          }
      });
  })();

  window.onload = function() {
    window.dendryUI.loadSettings({show_portraits: true});
    if (localStorage['kpd_language'] == "en") {
        window.loadEnglish();
    } else {
        window.dendryUI.language = "de";
    }
    if (window.dendryUI.dark_mode) {
        document.body.classList.add('dark-mode');
    }
    if (window.dendryUI.font_size != 1.1) {
        var fs = window.dendryUI.font_size;
        var sidebar_fs = fs - 0.1;
        document.getElementById("content").setAttribute("style", "font-size: " + fs + "em;");
        document.getElementById("stats_sidebar").setAttribute("style", "font-size: " + sidebar_fs + "em;");
    }
    document.getElementById('font_size_value').textContent = (window.dendryUI.font_size || 1.1).toFixed(1) + "em";
    window.pinnedCardsDescription = (window.dendryUI.language === "en")
        ? "Advisor cards – actions are only usable once per 5 months."
        : "Beraterkarten – Aktionen sind nur alle 5 Monate nutzbar.";
  };

}());
