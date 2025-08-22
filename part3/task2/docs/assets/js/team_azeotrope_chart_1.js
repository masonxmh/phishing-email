// set up the chart
var width = 1000,
    height = 500,
    start = 0,
    end = 2.25,
    numSpirals = 4
    margin = {top:50,bottom:100,left:50,right:50};

var theta = function(r) {
    return numSpirals * Math.PI * r;
};

// used to assign nodes color by group
var color = d3.scaleOrdinal(d3.schemeCategory10);

var r = d3.min([width, height]) / 2 - 40;

var radius = d3.scaleLinear()
    .domain([start, end])
    .range([40, r]);
// create svg wrapper
var svg = d3.select("#chart").append("svg")
    .attr("width", width)
    .attr("height", height)
    .append("g")
    .attr("transform", "translate(" + width / 2 + "," + height / 2 + ")");

var points = d3.range(start, end + 0.001, (end - start) / 1000);

var spiral = d3.radialLine()
  .curve(d3.curveCardinal)
  .angle(theta)
  .radius(radius);

var path = svg.append("path")
  .datum(points)
  .attr("id", "spiral")
  .attr("d", spiral)
  .style("fill", "none")
  .style("stroke", "steelblue");

var spiralLength = path.node().getTotalLength(),
    N = 365,  //365 days/year
    barWidth = (spiralLength / N) - 1;

var someData = [];
d3.json("assets/data/team_azeotrope_chart_1.json").then(function(emailData) {
      
  console.log(emailData);
  var parseTime = d3.timeParse("%Y-%m-%d");  //define parse time function
  
  emailData.forEach(function(data){
    data.date = parseTime(data.date);
    data.group = data.date.getMonth();
    
  })
  
  // get time scale by index
  var timeScale = d3.scaleTime()
    .domain(d3.extent(emailData, function(d){
      return d.date;
    }))
    .range([0, spiralLength]);
 
    
  // yScale for the bar height
  var yScale = d3.scaleLinear()
    .domain([0, d3.max(emailData, function(d){
      return d.value;
    })])
    .range([0, (r / numSpirals) - 10]);

  svg.selectAll("rect")
    .data(emailData)
    .enter()
    .append("rect")
    .attr("x", function(d,i){
    
      var linePer = timeScale(d.date),
          posOnLine = path.node().getPointAtLength(linePer),
          angleOnLine = path.node().getPointAtLength(linePer - barWidth);
    
      d.linePer = linePer; // % distance are on the spiral
      d.x = posOnLine.x; // x postion on the spiral
      d.y = posOnLine.y; // y position on the spiral
      
      d.a = (Math.atan2(angleOnLine.y, angleOnLine.x) * 180 / Math.PI) - 90; //angle at the spiral position
      return d.x;
    })
    .attr("y", function(d){
      return d.y;
    })
    .attr("width", function(d){
      return barWidth;
    })
    .attr("height", function(d){
      // console.log(d.value)
      return yScale(d.value);
    })
    .style("fill", function(d){return color(d.group);})
    .style("stroke", "none")
    .attr("transform", function(d){
      return "rotate(" + d.a + "," + d.x  + "," + d.y + ")"; // rotate the bar
    });
   
   // add date labels
   var tF = d3.timeFormat("%b %Y"),
   firstInMonth = {};

  svg.selectAll("text")
  .data(emailData)
  .enter()
  .append("text")
  .attr("dy", 10)
  .style("text-anchor", "start")
  .style("font", "10px arial")
  .append("textPath")
  // only add for the first of each month
  .filter(function(d){
    var sd = tF(d.date);
    if (!firstInMonth[sd]){
      firstInMonth[sd] = 1;
      return true;
    }
    return false;
  })
  .text(function(d){
    return tF(d.date);
  })
  // place text along spiral
  .attr("xlink:href", "#spiral")
  .style("fill", "grey")
  .attr("startOffset", function(d){
    return ((d.linePer / spiralLength) * 100) + "%";
  })

//  // add tooltip
 var tooltip = d3.select("#chart")
  .append('div')
  .attr('class', 'tooltip');

 tooltip.append('div')
 .attr('class', 'date');
 tooltip.append('div')
 .attr('class', 'value');
 
 svg.selectAll("rect")
 .on('mouseover', function(d,i) {
    
     tooltip.select('.date').html("Date: <b>" + i.date.toDateString() + "</b>");
     tooltip.select('.value').html("Value: <b>" + i.value + "</b>");

     d3.select(this)
     .style("fill","#FFFFFF")
     .style("stroke","#000000")
     .style("stroke-width","2px");

     tooltip.style('display', 'block');
     tooltip.style('opacity',2);

 })
 .on('mousemove', function(d) {
     tooltip.style('top', (d3.event.layerY + 10) + 'px')
     .style('left', (d3.event.layerX - 25) + 'px');
 })
 .on('mouseout', function(d) {
     d3.selectAll("rect")
     .style("fill", function(d){return color(d.group);})
     .style("stroke", "none")

     tooltip.style('display', 'none');
     tooltip.style('opacity',0);
 });

})   
  





  
  var someData = [];
  for (var i = 0; i < N; i++) {
    var currentDate = new Date();
    currentDate.setDate(currentDate.getDate() + i);
    someData.push({
      date: currentDate,
      value: Math.random(),
      group: currentDate.getMonth()
    });
  }
  console.log(someData);


  
  

  
  
 








 


