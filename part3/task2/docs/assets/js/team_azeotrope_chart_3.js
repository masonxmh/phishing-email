d3.json("assets/data/team_azeotrope_chart_3.json", function(data) {

    console.log(data);

    var colors = {
        "credential_phishing": "#da4480"
        ,"malware":    "#5ab449"
        ,"reconnaissance":    "#7f5acd"
        ,"social_engineering":        "#aab740"
        };

    var sortOrder =["credential_phishing","malware","reconnaissance","social_engineering"]


    function sort(a,b){ return d3.ascending(sortOrder.indexOf(a),sortOrder.indexOf(b)); }

    var ch = viz.ch()
      .data(data)
      .padding(.01)
      .sort(sort)
	  .innerRadius(180)
	  .outerRadius(200)
	  .duration(1000)
	  .chordOpacity(0.2)
	  .labelPadding(0.5)
      .fill(function(d){ return colors[d];});



      var svg = d3.select("#chart").append("svg").attr("width", width + margin.right + margin.left)
      .attr("height", height + margin.left + margin.right);
      
      svg.append("g").attr("transform", "translate(" + width / 2 + "," + height / 2 + ")").call(ch);
      
      // adjust height of frame in bl.ocks.org
      d3.select(self.frameElement).style("height", height+"px").style("width", width+"px");     

})

var width = 800,
    height = 800,
    margin = {top:50,bottom:100,left:50,right:50};
