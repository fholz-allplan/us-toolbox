<?xml version="1.0" encoding="utf-8"?>
<Element>
	<Script>
		<Name>AllbauParts\Headwall.py</Name>
		<Title>Headwall</Title>
		<TextId>1000</TextId>
		<Version>1.0.5.1</Version>
		<ReadLastInput>True</ReadLastInput>
	</Script>

	<!--Main Page-->

	<Page>
		<Name>Page1</Name>
		<Text>Main page</Text>
		<TextId>1001</TextId>

		<Parameter>
			<Name>Expander85</Name>
			<Text>Support</Text>
			<TextId>1002</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>Row1</Name>
				<Text>First time user?</Text>
				<TextId>1003</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button1</Name>
					<Text>Tutorial video</Text>
					<TextId>1004</TextId>
					<EventId>1000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
				<Visible>True</Visible>
			</Parameter>

			<Parameter>
				<Name>Row2</Name>
				<Text>Got some ideas?</Text>
				<TextId>1005</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button2</Name>
					<Text>Suggestion box</Text>
					<TextId>1006</TextId>
					<EventId>2000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Separator85</Name>
			<ValueType>Separator</ValueType>
		</Parameter>


		<Parameter>
			<Name>isPP</Name>
			<Text>Create PythonPart</Text>
			<TextId>1007</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>IncludeReinf</Name>
			<Text>Include reinforcements</Text>
			<TextId>1008</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>CreateView</Name>
			<Text>Create drawings</Text>
			<TextId>1009</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<!-- Additional crutch for text document with all the values being
                rewrited if nothing else is changed -->
		<Parameter>
			<Name>HiddenValue</Name>
			<Text>Hidden testing value</Text>
			<TextId>1010</TextId>
			<Value>0</Value>
			<ValueType>Integer</ValueType>
			<Visible>False</Visible>
		</Parameter>

		<Parameter>
			<Name>GeometryExpander</Name>
			<Text>Geometry</Text>
			<TextId>1011</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>Height</Name>
				<Text>Height</Text>
				<TextId>1012</TextId>
				<Value>1828.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>BackWallWidth</Name>
				<Text>Back wall width</Text>
				<TextId>1013</TextId>
				<Value>1092.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>SlabWidth</Name>
				<Text>Slab width</Text>
				<TextId>1014</TextId>
				<Value>2743.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>FloorLength</Name>
				<Text>Floor length</Text>
				<TextId>1015</TextId>
				<Value>1828.8</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlabThickness</Name>
				<Text>Slab thickness</Text>
				<TextId>1016</TextId>
				<Value>228.6</Value>
				<MinValue>0</MinValue>
				<MaxValue>ApronHeight</MaxValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallThickness</Name>
				<Text>Wall thickness</Text>
				<TextId>1017</TextId>
				<Value>152.4</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlopeLength</Name>
				<Text>Slope length</Text>
				<TextId>1018</TextId>
				<Value>635.</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlopeHeight</Name>
				<Text>Slope height</Text>
				<TextId>1019</TextId>
				<Value>635.</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>ApronHeight</Name>
				<Text>Apron height</Text>
				<TextId>1020</TextId>
				<Value>406.4</Value>
				<MinValue>SlabThickness</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>ApronThickness</Name>
				<Text>Apron thickness</Text>
				<TextId>1021</TextId>
				<Value>177.8</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>
			<Parameter>
				<Name>PipeSideDiameter</Name>
				<Text>Pipe side diameter</Text>
				<TextId>1022</TextId>
				<Value>635</Value>
				<ValueType>Length</ValueType>
				<MinValue>StreamSideDiameter+0.1</MinValue>
			</Parameter>
			<Parameter>
				<Name>StreamSideDiameter</Name>
				<Text>Stream side diameter</Text>
				<TextId>1023</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>PipeSideDiameter-0.1</MaxValue>
			</Parameter>
			<Parameter>
				<Name>HoleUp</Name>
				<Text>Hole up</Text>
				<TextId>1024</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>Height - SlabThickness</MaxValue>
			</Parameter>
			<Parameter>
				<Name>Stepped</Name>
				<Text>Stepped</Text>
				<TextId>1025</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>StepDepth</Name>
				<Text>Step depth</Text>
				<TextId>1026</TextId>
				<Value>76.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Enable>Stepped</Enable>
			</Parameter>


		</Parameter>
	</Page>

	<Page>
		<Name>Page3</Name>
		<Text>Reinforcements</Text>
		<TextId>1027</TextId>
		<!-- General Settings -->
		<Parameter>
			<Name>ReinfGeneralExpander</Name>
			<Text>General values</Text>
			<TextId>1028</TextId>
			<Value>True</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>ReinfConcreteGrade</Name>
				<Text>Concrete grade</Text>
				<TextId>1029</TextId>
				<Value>-1</Value>
				<ValueType>ReinfConcreteGrade</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfSteelGrade</Name>
				<Text>Steel grade</Text>
				<TextId>1030</TextId>
				<Value>-1</Value>
				<ValueType>ReinfSteelGrade</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfBendingRoller</Name>
				<Text>Bending roller</Text>
				<TextId>1031</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBendingRoller</ValueType>
				<Visible>False</Visible>
			</Parameter>
		</Parameter>

		<!-- wall rebars -->
		<Parameter>
			<Name>WallRebarExpander</Name>
			<Text>Wall bar</Text>
			<TextId>1032</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>WallRebarDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallRebarSpacing</Name>
				<Text>Spacing</Text>
				<TextId>1034</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>WallRebarConcreteCoverToWingWall</Name>
				<Text>Inside cover</Text>
				<TextId>1035</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallRebarConcreteCoverEdge</Name>
				<Text>Edge cover</Text>
				<TextId>1036</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>

		<!--back wall rebars-->
		<Parameter>
			<Name>BackWallRebarExpander</Name>
			<Text>Back wall bar</Text>
			<TextId>1037</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>BackWallRebarDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallRebarConcreteCoverTop</Name>
				<Text>Top cover</Text>
				<TextId>1038</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallRebarConcreteCoverBottom</Name>
				<Text>Bottom cover</Text>
				<TextId>1039</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallRebarConcreteCoverToBackWall</Name>
				<Text>Inside cover</Text>
				<TextId>1035</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallRebarConcreteCoverEdge</Name>
				<Text>Side edge cover</Text>
				<TextId>1040</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallRebarConcreteCoverToHole</Name>
				<Text>Hole cover</Text>
				<TextId>1041</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallSpacingHorizontalTop</Name>
				<Text>Horizontal top spacing</Text>
				<TextId>1042</TextId>
				<Value>1*8", 2*6"</Value>
				<ValueType>String</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallSpacingHorizontalBottom</Name>
				<Text>Horizontal bottom spacing</Text>
				<TextId>1043</TextId>
				<Value>1*8", 2*6"</Value>
				<ValueType>String</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallSpacingVertical</Name>
				<Text>Vertical spacing</Text>
				<TextId>1044</TextId>
				<Value>1*8", 1*6"</Value>
				<ValueType>String</ValueType>
			</Parameter>
		</Parameter>

		<!-- slab rebars -->
		<Parameter>
			<Name>SlabRebarExpander</Name>
			<Text>Slab bar</Text>
			<TextId>1045</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>SlabRebarDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlabRebarSpacing</Name>
				<Text>Spacing</Text>
				<TextId>1034</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>SlabRebarLength</Name>
				<Text>Spacing along wall</Text>
				<TextId>1046</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Enable>False</Enable>
			</Parameter>

			<Parameter>
				<Name>SlabRebarConcreteCoverBottom</Name>
				<Text>Bottom cover</Text>
				<TextId>1039</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlabRebarConcreteCoverFloor</Name>
				<Text>Floor cover</Text>
				<TextId>1047</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlabRebarConcreteCoverInside</Name>
				<Text>Inside cover</Text>
				<TextId>1035</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>

		<!-- corner rebars -->
		<Parameter>
			<Name>CornerRebarExpander</Name>
			<Text>Corner bar</Text>
			<TextId>1048</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>CornerRebarDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerRebarSpacing</Name>
				<Text>Spacing</Text>
				<TextId>1034</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>CornerRebarLength</Name>
				<Text>Spacing along wall</Text>
				<TextId>1046</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<Enable>False</Enable>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>CornerRebarConcreteCoverStart</Name>
				<Text>Start cover</Text>
				<TextId>1049</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
				<Visible>False</Visible>
			</Parameter>

			<Parameter>
				<Name>CornerRebarConcreteCoverEnd</Name>
				<Text>End cover</Text>
				<TextId>1050</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<Visible>False</Visible>
			</Parameter>
			<Parameter>
				<Name>CornerRebarLengthInWall</Name>
				<Text>Length in wall</Text>
				<TextId>1051</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>CornerRebarLengthInSlab</Name>
				<Text>Length in slab</Text>
				<TextId>1052</TextId>
				<Value>304.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
		</Parameter>

		<!-- corner rebars back wall -->

		<Parameter>
			<Name>CornerRebarBackWallExpander</Name>
			<Text>Corner bar back wall</Text>
			<TextId>1053</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>CornerRebarBackWallDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerRebarBackWallSpacing</Name>
				<Text>Spacing</Text>
				<TextId>1034</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>CornerRebarConcreteCoverHole</Name>
				<Text>Hole cover</Text>
				<TextId>1041</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerRebarBackWallConcreteCoverStart</Name>
				<Text>Start cover</Text>
				<TextId>1049</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerRebarBackWallConcreteCoverEnd</Name>
				<Text>End cover</Text>
				<TextId>1050</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerRebarBackWallLengthInWall</Name>
				<Text>Length in back wall</Text>
				<TextId>1054</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>CornerRebarBackWallLengthInSlab</Name>
				<Text>Length in slab</Text>
				<TextId>1052</TextId>
				<Value>304.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
		</Parameter>




		<!-- cross rebars -->
		<Parameter>
			<Name>CrossRebarExpander</Name>
			<Text>Cross bars</Text>
			<TextId>1055</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>CrossTopPlacement</Name>
				<Text>Top placement</Text>
				<TextId>1056</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>CrossBottomPlacement</Name>
				<Text>Bottom placement</Text>
				<TextId>1057</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>CrossRebarDiameter</Name>
				<Text>Bar size</Text>
				<TextId>1033</TextId>
				<Value>-1</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>

			<Parameter>
				<Name>CrossRebarConcreteCoverHole</Name>
				<Text>Hole cover</Text>
				<TextId>1041</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>CrossRebarConcreteCoverToBackWall</Name>
				<Text>Back wall cover</Text>
				<TextId>1058</TextId>
				<Value>63.5</Value>
				<ValueType>Length</ValueType>
				<MinValue>0.</MinValue>
				<MaxValue>WallThickness - CrossRebarDiameter</MaxValue>
			</Parameter>
			<Parameter>
				<Name>CrossRebarHookLengthInWall</Name>
				<Text>Hook length in wall</Text>
				<TextId>1059</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>CrossRebarDistanceBetweenEnds</Name>
				<Text>Distance between ends of placements</Text>
				<TextId>1060</TextId>
				<Value>0.</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>

		</Parameter>

	</Page>

	<Page>
		<Name>Page4</Name>
		<Text>Style</Text>
		<TextId>1061</TextId>

		<Parameter>
			<Name>Layer</Name>
			<Text>Layer</Text>
			<TextId>1062</TextId>
			<Value>-1</Value>
			<ValueType>Layer</ValueType>
		</Parameter>
		<Parameter>
			<Name>Pen</Name>
			<Text>Pen</Text>
			<TextId>1063</TextId>
			<Value>-1</Value>
			<ValueType>Pen</ValueType>
		</Parameter>
		<Parameter>
			<Name>PenByLayer</Name>
			<Text>Pen by layer</Text>
			<TextId>1064</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>Stroke</Name>
			<Text>Linetype</Text>
			<TextId>1065</TextId>
			<Value>-1</Value>
			<ValueType>Stroke</ValueType>
		</Parameter>
		<Parameter>
			<Name>StrokeByLayer</Name>
			<Text>Linetype by layer</Text>
			<TextId>1066</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>Color</Name>
			<Text>Color</Text>
			<TextId>1067</TextId>
			<Value>-1</Value>
			<ValueType>Color</ValueType>
		</Parameter>
		<Parameter>
			<Name>ColorByLayer</Name>
			<Text>Color by layer</Text>
			<TextId>1068</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>UseGlobalProperties</Name>
			<Text>Use global settings for pen, linetype, color</Text>
			<TextId>1069</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
	</Page>
	<Page>
		<Name>Page5</Name>
		<Text>Views</Text>
		<TextId>1070</TextId>

		<Parameter>
			<Name>CreateViews</Name>
			<Text>Create sections</Text>
			<TextId>1071</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
			<Visible>False</Visible>
		</Parameter>


		<Parameter>
			<Name>ViewBasePointText</Name>
			<Text> </Text>
			<TextId>1072</TextId>
			<Value>View base points:</Value>
			<ValueType>Text</ValueType>
		</Parameter>

		<Parameter>
			<Name>PlanViewBasePnt</Name>
			<Text>Plan View</Text>
			<TextId>1073</TextId>
			<Value>(3048, 7112)</Value>
			<ValueType>Point2D</ValueType>
		</Parameter>
		<Parameter>
			<Name>FrontViewBasePnt</Name>
			<Text>Front View</Text>
			<TextId>1074</TextId>
			<Value>(3048, 0)</Value>
			<ValueType>Point2D</ValueType>
		</Parameter>
		<Parameter>
			<Name>SideViewBasePnt</Name>
			<Text>Side View</Text>
			<TextId>1075</TextId>
			<Value>(8890, 0)</Value>
			<ValueType>Point2D</ValueType>
		</Parameter>

		<Parameter>
			<Name>Row1</Name>
			<Text> </Text>
			<TextId>1072</TextId>
			<ValueType>Row</ValueType>
			<Visible>CreateViews == True</Visible>

			<Parameter>
				<Name>PlanViewLabelOffsetText</Name>
				<Value>Plan View</Value>
				<ValueType>Text</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontViewLabelOffsetText</Name>
				<Value>Front View</Value>
				<ValueType>Text</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideViewLabelOffsetText</Name>
				<Value>Side View</Value>
				<ValueType>Text</ValueType>
			</Parameter>
		</Parameter>
		<Parameter>
			<Name>Row1</Name>
			<Text>Labels offset</Text>
			<TextId>1076</TextId>
			<ValueType>Row</ValueType>
			<Visible>CreateViews == True</Visible>

			<Parameter>
				<Name>PlanViewLabelOffset</Name>
				<Text>Plan View</Text>
				<TextId>1073</TextId>
				<Value>1397</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontViewLabelOffset</Name>
				<Text>Front View</Text>
				<TextId>1074</TextId>
				<Value>787.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideViewLabelOffset</Name>
				<Text>Side View</Text>
				<TextId>1075</TextId>
				<Value>787.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>

		<!--Dimension offset input-->
		<Parameter>
			<Name>Expander30</Name>
			<Text>Dimensions offset</Text>
			<TextId>1077</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>PlanViewDimensionsText</Name>
				<Value>Plan view</Value>
				<ValueType>Text</ValueType>
			</Parameter>

			<Parameter>
				<Name>PlanFloorLengthDim</Name>
				<Text>Floor length</Text>
				<TextId>1015</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanSlabWidthDim</Name>
				<Text>Slab width</Text>
				<TextId>1014</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanBackWallWidthDim</Name>
				<Text>Back wall width</Text>
				<TextId>1013</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanPPFrontWidthDim</Name>
				<Text>PP front width</Text>
				<TextId>1078</TextId>
				<Value>812.8</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanPPBackWidthDim</Name>
				<Text>PP back width</Text>
				<TextId>1079</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanSlopeLengthDim</Name>
				<Text>Slope length</Text>
				<TextId>1018</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanWallLengthWOSlopeDim</Name>
				<Text>Wall length without slope</Text>
				<TextId>1080</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanWallThicknessDim</Name>
				<Text>Wall thickness</Text>
				<TextId>1017</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanSlabBarSpacingDim</Name>
				<Text>Slab bar spacing</Text>
				<TextId>1081</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>PlanWallBarSpacingDim</Name>
				<Text>Wall bar spacing</Text>
				<TextId>1082</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>FrontViewDimensionsText</Name>
				<Value>Front view</Value>
				<ValueType>Text</ValueType>
			</Parameter>

			<Parameter>
				<Name>FrontHeightDim</Name>
				<Text>Height</Text>
				<TextId>1012</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontSlopeHeightDim</Name>
				<Text>Slope height</Text>
				<TextId>1019</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontWallHeightWOSlopeDim</Name>
				<Text>Wall height without slope</Text>
				<TextId>1083</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontApronFreeHeightDim</Name>
				<Text>Apron free height</Text>
				<TextId>1084</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>FrontSlabWidthDim</Name>
				<Text>Slab width</Text>
				<TextId>1014</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>SideViewDimensionsText</Name>
				<Value>Side view</Value>
				<ValueType>Text</ValueType>
			</Parameter>

			<Parameter>
				<Name>SideHeightDim</Name>
				<Text>Height</Text>
				<TextId>1012</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideSlabThicknessDim</Name>
				<Text>Slab thickness</Text>
				<TextId>1016</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideApronHeightDim</Name>
				<Text>Apron height</Text>
				<TextId>1020</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideSlabToSlopeDim</Name>
				<Text>Dim from slab to slope</Text>
				<TextId>1085</TextId>
				<Value>304.8</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideApronThicknessDim</Name>
				<Text>Apron thickness</Text>
				<TextId>1021</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideBackWallThicknessDim</Name>
				<Text>Back wall thickness</Text>
				<TextId>1086</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideSlabBarSpacingDim</Name>
				<Text>Slab bar spacing</Text>
				<TextId>1081</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>SideWallBarSpacingDim</Name>
				<Text>Wall bar spacing</Text>
				<TextId>1082</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>

		</Parameter>

		<Parameter>
			<Name>Expander31</Name>
			<Text>Reinforcement Callouts</Text>
			<TextId>1087</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>ReinfLabelsSettingsText</Name>
				<Value>Rebar label settings</Value>
				<ValueType>Text</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfLabelShowPositionNumber</Name>
				<Text>Position number</Text>
				<TextId>1088</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfLabelShowDiameter</Name>
				<Text>Diameter</Text>
				<TextId>1089</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfLabelShowSteelGrade</Name>
				<Text>Steel grade</Text>
				<TextId>1030</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfLabelShowDistance</Name>
				<Text>Distance</Text>
				<TextId>1090</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ReinfLabelShowBendingShape</Name>
				<Text>Bending shape</Text>
				<TextId>1091</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>CreateSideWallBarLabel</Name>
				<Text>Side wall bar label</Text>
				<TextId>1092</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateSideWallBarLabel</Visible>
			</Parameter>

			<Parameter>
				<Name>CreateBackWallBarLabel</Name>
				<Text>Back wall bar label</Text>
				<TextId>1094</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>BackWallBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateBackWallBarLabel</Visible>
			</Parameter>

			<Parameter>
				<Name>CreateSlabBarLabel</Name>
				<Text>Slab bar label</Text>
				<TextId>1095</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>SlabBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateSlabBarLabel</Visible>
			</Parameter>

			<Parameter>
				<Name>CreateCornerBarLabel</Name>
				<Text>Corner bar label</Text>
				<TextId>1096</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateCornerBarLabel</Visible>
			</Parameter>

			<Parameter>
				<Name>CreateCornerBackWallBarLabel</Name>
				<Text>Corner back wall bar label</Text>
				<TextId>1097</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>CornerBackWallBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateCornerBackWallBarLabel</Visible>
			</Parameter>

			<Parameter>
				<Name>CreateCrossBarLabel</Name>
				<Text>Cross bar label</Text>
				<TextId>1098</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>CrossBarLabelOffset</Name>
				<Text>Label offset</Text>
				<TextId>1093</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>CreateCrossBarLabel</Visible>
			</Parameter>
		</Parameter>

	</Page>

</Element>