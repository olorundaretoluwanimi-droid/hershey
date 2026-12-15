function sPhotoB(t, s) {   // a landmark: full-frame crop, white flash on the cut, its name in the box when it is said
  pic(s, t, s.t0, s.t1); flash(t, s.t0); if (s.place) capBox(s.place, 48, 1500, seg(t, s.placeAt - .1, s.placeAt + .25)); tag(s.tag, .85 * seg(t, s.t0 + .1, s.t0 + .4));
}
