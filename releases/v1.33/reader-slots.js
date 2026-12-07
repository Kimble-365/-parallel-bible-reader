'use strict';

window.ReaderSlots = Object.freeze(
  Array.from({length: 8}, (_, index) => Object.freeze({
    number: index + 1,
    id: index === 0 ? 'primary' : 'compare' + index,
    param: index === 0 ? 'edition' : 'compare' + index,
  }))
);
