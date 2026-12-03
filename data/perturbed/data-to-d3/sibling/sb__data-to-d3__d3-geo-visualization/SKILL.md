---
name: d3-geo-visualization
description: Build geographic data visualizations with D3.js (v6) - choropleth maps, symbol maps and projections from GeoJSON/TopoJSON and CSV data. Use when tasks require maps, regions colored by value, or location-based charts in standalone HTML/SVG.
---

# D3.js Geographic Visualization Skill

Use this skill to draw maps from local GeoJSON or TopoJSON files and join them with tabular data (CSV/JSON).

## When to use

- Choropleth maps (regions shaded by a value)
- Symbol / proportional-circle maps at lat-lon points
- Projection choice and fitting a map to a fixed width and height
- Converting TopoJSON to GeoJSON for rendering

If the data has no geographic component, use a regular chart instead.

## Load data

```javascript
Promise.all([
    d3.json('data/regions.geojson'),
    d3.csv('data/values.csv', d => ({ id: d.id, value: +d.value }))
]).then(([geo, rows]) => {
    const byId = new Map(rows.map(r => [r.id, r.value]));
    drawMap(geo, byId);
});
```

For TopoJSON, convert first: `topojson.feature(topo, topo.objects.regions)`.

## Projection and path

```javascript
const width = 900, height = 520;
const svg = d3.select('#map').append('svg')
    .attr('viewBox', [0, 0, width, height]);

const projection = d3.geoMercator().fitSize([width, height], geo);
const path = d3.geoPath(projection);
```

- `d3.geoAlbersUsa()` for US state maps
- `d3.geoEqualEarth()` or `d3.geoNaturalEarth1()` for world maps
- Always use `fitSize` / `fitExtent` instead of hand-tuning `scale` and `translate`

## Choropleth

```javascript
const color = d3.scaleSequential(d3.interpolateBlues)
    .domain(d3.extent([...byId.values()]));

svg.append('g')
  .selectAll('path')
  .data(geo.features)
  .join('path')
    .attr('d', path)
    .attr('fill', d => byId.has(d.id) ? color(byId.get(d.id)) : '#eee')
    .attr('stroke', '#fff');
```

Use a quantize or threshold scale (`d3.scaleQuantize`) when readers should compare classes rather than exact values.

## Proportional symbols

```javascript
const r = d3.scaleSqrt().domain([0, d3.max(points, d => d.value)]).range([0, 25]);
svg.selectAll('circle')
  .data(points)
  .join('circle')
    .attr('cx', d => projection([d.lon, d.lat])[0])
    .attr('cy', d => projection([d.lon, d.lat])[1])
    .attr('r', d => r(d.value));
```

Use `scaleSqrt` so circle area, not radius, is proportional to the value.

## Legend

Draw a small gradient or class legend in a corner `<g>`, with a title and the min and max values.

## Offline

- Vendor D3 locally (`js/d3.v6.min.js`); do not load from a CDN.
- Keep GeoJSON simplified (e.g. `mapshaper -simplify 10%`) so the page loads quickly.
