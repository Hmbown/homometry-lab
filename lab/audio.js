'use strict';

// Procedural acoustic engine for Homometry Lab.
// Generates warm upright-piano tones (detuned unison + mild string inharmonicity +
// hammer felt transient + synthetic wooden room impulse response), dry wooden stick
// clicks, crisp drum hits, and subtle UI switch plucks. Works 100% offline with zero
// external audio fetches.
window.HomometryAudio = (() => {
  let ctx = null;
  let master = null;
  let dryBus = null;
  let wetBus = null;
  let activeNodes = new Set();
  let muted = false;

  function ensureContext() {
    if (muted) return null;
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx) return null;
    if (!ctx) {
      ctx = new AudioCtx();
      master = ctx.createGain();
      master.gain.value = 0.88;

      const compressor = ctx.createDynamicsCompressor();
      compressor.threshold.value = -14;
      compressor.knee.value = 18;
      compressor.ratio.value = 4;
      compressor.attack.value = 0.004;
      compressor.release.value = 0.16;

      dryBus = ctx.createGain();
      dryBus.gain.value = 0.86;

      wetBus = ctx.createGain();
      wetBus.gain.value = 0.24;

      const convolver = ctx.createConvolver();
      convolver.buffer = buildRoomImpulse(ctx, 1.35, 2.8);

      dryBus.connect(compressor);
      wetBus.connect(convolver);
      convolver.connect(compressor);
      compressor.connect(master);
      master.connect(ctx.destination);
    }
    if (ctx.state === 'suspended') {
      ctx.resume().catch(() => {});
    }
    return ctx;
  }

  function buildRoomImpulse(audioCtx, duration, decay) {
    const rate = audioCtx.sampleRate;
    const length = Math.floor(rate * duration);
    const impulse = audioCtx.createBuffer(2, length, rate);
    // Deterministic PRNG for consistent acoustic colour across sessions.
    let seed = 1393047;
    const rand = () => {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      return (seed / 0xffffffff) * 2 - 1;
    };
    for (let ch = 0; ch < 2; ch++) {
      const data = impulse.getChannelData(ch);
      let lp = 0;
      for (let i = 0; i < length; i++) {
        const t = i / length;
        const env = Math.pow(1 - t, decay);
        const white = rand();
        // Warm low-pass damping for a wooden room feel.
        lp = lp * 0.72 + white * 0.28;
        data[i] = lp * env * 0.55;
      }
    }
    return impulse;
  }

  function track(node) {
    activeNodes.add(node);
    node.onended = () => {
      activeNodes.delete(node);
      try { node.disconnect(); } catch (_) {}
    };
    return node;
  }

  function stopAll() {
    for (const node of activeNodes) {
      try { node.stop(); } catch (_) {}
      try { node.disconnect(); } catch (_) {}
    }
    activeNodes.clear();
  }

  function setMuted(value) {
    muted = Boolean(value);
    if (muted) stopAll();
  }

  function isMuted() {
    return muted;
  }

  function midiToHz(midi) {
    return 440 * Math.pow(2, (midi - 69) / 12);
  }

  // Warm upright piano voice using harmonic partials with mild stiffness inharmonicity
  // and a soft felt hammer thump.
  function pianoNote(midi, startOffset = 0, duration = 1.9, velocity = 0.26) {
    const audio = ensureContext();
    if (!audio) return;
    const t0 = audio.currentTime + Math.max(0.015, startOffset);
    const f0 = midiToHz(midi);

    const voiceBus = audio.createGain();
    voiceBus.gain.setValueAtTime(1, t0);

    const toneFilter = audio.createBiquadFilter();
    toneFilter.type = 'lowpass';
    toneFilter.frequency.setValueAtTime(Math.min(7200, f0 * 9.5), t0);
    toneFilter.frequency.exponentialRampToValueAtTime(Math.max(480, f0 * 2.4), t0 + duration * 0.85);
    toneFilter.Q.value = 0.7;

    voiceBus.connect(toneFilter);
    toneFilter.connect(dryBus);
    toneFilter.connect(wetBus);

    // String stiffness coefficient B (upright piano character)
    const B = 0.00024;
    const partials = [
      { n: 1, gain: 1.0, detune: -1.4, decay: 1.0 },
      { n: 1, gain: 0.58, detune: 1.6, decay: 0.96 },
      { n: 2, gain: 0.44, detune: 0.5, decay: 0.68 },
      { n: 3, gain: 0.21, detune: -0.6, decay: 0.46 },
      { n: 4, gain: 0.11, detune: 0.8, decay: 0.31 },
      { n: 5, gain: 0.055, detune: -0.4, decay: 0.22 },
    ];

    partials.forEach(({ n, gain, detune, decay }) => {
      const freq = f0 * n * Math.sqrt(1 + B * n * n);
      if (freq > 11000) return;
      const osc = track(audio.createOscillator());
      const env = audio.createGain();
      osc.type = n === 1 ? 'triangle' : 'sine';
      osc.frequency.setValueAtTime(freq, t0);
      osc.detune.setValueAtTime(detune, t0);

      const peak = velocity * gain * 0.42;
      const tail = Math.max(0.18, duration * decay);
      env.gain.setValueAtTime(0.0001, t0);
      env.gain.linearRampToValueAtTime(peak, t0 + 0.008);
      env.gain.exponentialRampToValueAtTime(Math.max(0.0001, peak * 0.34), t0 + 0.14);
      env.gain.exponentialRampToValueAtTime(0.0001, t0 + tail);

      osc.connect(env);
      env.connect(voiceBus);
      osc.start(t0);
      osc.stop(t0 + tail + 0.04);
    });

    // Subtle felt hammer transient
    const noiseLen = Math.floor(audio.sampleRate * 0.026);
    const noiseBuf = audio.createBuffer(1, noiseLen, audio.sampleRate);
    const ch = noiseBuf.getChannelData(0);
    for (let i = 0; i < noiseLen; i++) {
      ch[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / noiseLen, 2.2);
    }
    const noise = track(audio.createBufferSource());
    noise.buffer = noiseBuf;
    const bp = audio.createBiquadFilter();
    bp.type = 'bandpass';
    bp.frequency.setValueAtTime(Math.min(3400, f0 * 3.8), t0);
    bp.Q.value = 1.6;
    const nGain = audio.createGain();
    nGain.gain.setValueAtTime(velocity * 0.14, t0);
    nGain.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.025);
    noise.connect(bp);
    bp.connect(nGain);
    nGain.connect(dryBus);
    noise.start(t0);
    noise.stop(t0 + 0.03);
  }

  function playChord(pitchClasses, options = {}) {
    const {
      baseMidi = 60,
      arpeggiate = true,
      step = 0.24,
      sustain = 2.05,
      velocity = 0.24,
      onNote = null,
    } = options;
    const audio = ensureContext();
    if (!audio) return [];
    const timers = [];
    const sorted = [...pitchClasses].sort((a, b) => a - b);

    if (arpeggiate) {
      sorted.forEach((pc, idx) => {
        const delay = idx * step;
        pianoNote(baseMidi + pc, delay, 0.95, velocity);
        if (onNote) {
          timers.push(setTimeout(() => onNote([pc]), Math.round(delay * 1000)));
        }
      });
      const chordDelay = sorted.length * step + 0.22;
      sorted.forEach((pc) => {
        pianoNote(baseMidi + pc, chordDelay, sustain, velocity * 0.86);
      });
      if (onNote) {
        timers.push(setTimeout(() => onNote(sorted), Math.round(chordDelay * 1000)));
        timers.push(setTimeout(() => onNote([]), Math.round((chordDelay + sustain * 0.78) * 1000)));
      }
    } else {
      sorted.forEach((pc) => {
        pianoNote(baseMidi + pc, 0.02, sustain, velocity * 0.9);
      });
      if (onNote) {
        onNote(sorted);
        timers.push(setTimeout(() => onNote([]), Math.round(sustain * 780)));
      }
    }
    return timers;
  }

  // Dry wooden clack for the six sticks snapping together or pulling apart.
  function woodClick(pitchIndex = 3, delay = 0, gainAmount = 0.18) {
    const audio = ensureContext();
    if (!audio) return;
    const t0 = audio.currentTime + Math.max(0.01, delay);
    const freq = 340 + (6 - pitchIndex) * 76;

    const osc = track(audio.createOscillator());
    const env = audio.createGain();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(freq * 1.45, t0);
    osc.frequency.exponentialRampToValueAtTime(freq, t0 + 0.018);

    env.gain.setValueAtTime(0.0001, t0);
    env.gain.linearRampToValueAtTime(gainAmount, t0 + 0.002);
    env.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.058);

    osc.connect(env);
    env.connect(dryBus);
    osc.start(t0);
    osc.stop(t0 + 0.065);
  }

  // Crisp rhythmic drum hit for the 12-step clock loop.
  function drumHit(accent = false, isB = false) {
    const audio = ensureContext();
    if (!audio) return;
    const t0 = audio.currentTime + 0.008;

    // Body tone
    const osc = track(audio.createOscillator());
    const env = audio.createGain();
    const base = isB ? 168 : 142;
    osc.type = 'sine';
    osc.frequency.setValueAtTime(accent ? base * 1.55 : base * 1.25, t0);
    osc.frequency.exponentialRampToValueAtTime(base * 0.56, t0 + 0.09);

    env.gain.setValueAtTime(0.0001, t0);
    env.gain.linearRampToValueAtTime(accent ? 0.34 : 0.24, t0 + 0.003);
    env.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.14);

    osc.connect(env);
    env.connect(dryBus);
    osc.start(t0);
    osc.stop(t0 + 0.16);

    // Crisp rim click
    const nLen = Math.floor(audio.sampleRate * 0.016);
    const nBuf = audio.createBuffer(1, nLen, audio.sampleRate);
    const d = nBuf.getChannelData(0);
    for (let i = 0; i < nLen; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / nLen);
    const src = track(audio.createBufferSource());
    src.buffer = nBuf;
    const hp = audio.createBiquadFilter();
    hp.type = 'bandpass';
    hp.frequency.setValueAtTime(isB ? 2200 : 1650, t0);
    hp.Q.value = 2.0;
    const nGain = audio.createGain();
    nGain.gain.setValueAtTime(accent ? 0.18 : 0.11, t0);
    nGain.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.016);
    src.connect(hp);
    hp.connect(nGain);
    nGain.connect(dryBus);
    src.start(t0);
    src.stop(t0 + 0.02);
  }

  // Soft muted pulse on empty steps during rhythm playback so listener feels the grid.
  function tickPulse() {
    const audio = ensureContext();
    if (!audio) return;
    const t0 = audio.currentTime + 0.008;
    const osc = track(audio.createOscillator());
    const env = audio.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(980, t0);
    env.gain.setValueAtTime(0.0001, t0);
    env.gain.linearRampToValueAtTime(0.024, t0 + 0.002);
    env.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.018);
    osc.connect(env);
    env.connect(dryBus);
    osc.start(t0);
    osc.stop(t0 + 0.022);
  }

  // Gentle chime when a visitor discovers a twin or breaks a tie.
  function chime(notes = [60, 63, 67]) {
    notes.forEach((m, idx) => pianoNote(m, idx * 0.075, 1.3, 0.16));
  }

  return {
    pianoNote,
    playChord,
    woodClick,
    drumHit,
    tickPulse,
    chime,
    stopAll,
    setMuted,
    isMuted,
  };
})();
