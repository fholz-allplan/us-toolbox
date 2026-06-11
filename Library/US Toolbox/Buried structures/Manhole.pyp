<?xml version="1.0" encoding="utf-8"?>
<Element>
    <Script>
        <Name>AllbauParts\Manhole\Manhole.py</Name>
        <Version>1.0.16.0</Version>
        <Text>Manhole</Text>
        <Title>Manhole</Title>
        <TextId>1000</TextId>
        <ReadLastInput>False</ReadLastInput>
    </Script>

    <Page>
        <Name>PageGeometry</Name>
        <Text>Geometry</Text>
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
            <Name>RadioGroupCreateAs</Name>
            <Text>Create as</Text>
            <TextId>1007</TextId>
            <Value>1</Value>
            <ValueType>RadioButtonGroup</ValueType>

            <Parameter>
                <Name>RadioButton1</Name>
                <Text>3D elements</Text>
                <TextId>1008</TextId>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>

            <Parameter>
                <Name>RadioButton2</Name>
                <Text>PythonPart</Text>
                <TextId>1009</TextId>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander0</Name>
			<Text>Geometry</Text>
			<TextId>1001</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>LowDiam</Name>
				<Text>Lower diameter</Text>
				<TextId>1010</TextId>
				<Value>1270</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>UpDiam</Name>
				<Text>Upper diameter</Text>
				<TextId>1011</TextId>
				<Value>609.6</Value>
				<MinValue>400</MinValue>>
				<MaxValue>LowDiam</MaxValue>>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>WallThickness</Name>
				<Text>Wall thickness</Text>
				<TextId>1012</TextId>
				<Value>127</Value>
				<MinValue>50</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>HeightSplit</Name>
				<Text>Height split</Text>
				<TextId>1013</TextId>
				<Value>914.4;2*609.6;;914.4</Value>
				<ImperialValue>36";2*24";36"</ImperialValue>
				<ValueType>String</ValueType>
			</Parameter>
			<Parameter>
				<Name>TotalHeight</Name>
				<Text>Total height</Text>
				<TextId>1014</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<Enable>False</Enable>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander1</Name>
			<Text>Foundation</Text>
			<TextId>1015</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>SlabHeight</Name>
					<Text>Slab height</Text>
					<TextId>1016</TextId>
					<Value>254</Value>
					<MinValue>50</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>SlabExtension</Name>
					<Text>Slab extension</Text>
					<TextId>1017</TextId>
					<Value>0</Value>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander2</Name>
			<Text>Cone</Text>
			<TextId>1018</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>ConeType</Name>
					<Text>Cone type</Text>
					<TextId>1019</TextId>
					<Value>Eccentric</Value>
					<ValueList>Eccentric|Concentric</ValueList>
					<ValueType>StringComboBox</ValueType>
					<Enable>LowDiam > UpDiam</Enable>
				</Parameter>

				<Parameter>
					<Name>LipThickness</Name>
					<Text>Lip height</Text>
					<TextId>1020</TextId>
					<Value>101.6</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander2</Name>
			<Text>Rings</Text>
			<TextId>1021</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>RingHeight</Name>
					<Text>Ring height</Text>
					<TextId>1022</TextId>
					<Value>254</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>RingCount</Name>
					<Text>Ring count</Text>
					<TextId>1023</TextId>
					<Value>1</Value>
					<MinValue>0</MinValue>>
					<MaxValue>30</MaxValue>>
					<ValueType>Integer</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander3</Name>
			<Text>Joints</Text>
			<TextId>1024</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
				<Parameter>
					<Name>JointType</Name>
					<Text>Joint type</Text>
					<TextId>1025</TextId>
					<Value>Symmetric</Value>
					<ValueList>Interior|Exterior|Symmetric</ValueList>
					<ValueType>StringComboBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointDepth</Name>
					<Text>Depth</Text>
					<TextId>1026</TextId>
					<Value>76.2</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointLength</Name>
					<Text>Length</Text>
					<TextId>1027</TextId>
					<Value>25.4</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointSlope</Name>
					<Text>Slope</Text>
					<TextId>1028</TextId>
					<Value>25.4</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander4</Name>
			<Text>Circular holes</Text>
			<TextId>1029</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

		<!-- Master parameter -->
		<Parameter>
			<Name>HolesCnt</Name>
			<Text>Holes count</Text>
			<TextId>1030</TextId>
			<Value>1</Value>
			<MinValue>1</MinValue>
			<MaxValue>20</MaxValue>
			<ValueType>Integer</ValueType>
		</Parameter>
		<!-- Master parameter-->

			<!--Table header-->
			<Parameter>
				<Name>Row1</Name>
				<Text> </Text>
				<TextId>1031</TextId>
				<Visible>HolesCnt > 0</Visible>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>HoleDiameterText</Name>
					<Value>Diameter</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>HoleUpText</Name>
					<Value>Hole up</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>HoleAngleText</Name>
					<Value>Angle</Value>
					<ValueType>Text</ValueType>
				</Parameter>

        	</Parameter>
			<!--End table header-->

			<Parameter>
				<Name>HolesData</Name>
				<Text>Holes Data</Text>
				<TextId>1032</TextId>
				<Value>[(0|0|0)] * 1</Value>
				<ValueType>tuple(Length, Length, Angle)</ValueType>  <!-- mixed data table-->
				<Visible>HolesCnt > 0</Visible>
				<Dimensions>HolesCnt</Dimensions>
        	</Parameter>

		</Parameter>  <!-- End circular holes expander-->

		<Parameter>
			<Name>Expander4</Name>
			<Text>Rectangular holes</Text>
			<TextId>1033</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

		<!-- Master parameter -->
		<Parameter>
			<Name>RectHolesCnt</Name>
			<Text>Holes count</Text>
			<TextId>1030</TextId>
			<Value>1</Value>
			<MinValue>1</MinValue>
			<MaxValue>20</MaxValue>
			<ValueType>Integer</ValueType>
		</Parameter>
		<!-- Master parameter-->

			<!--Table header-->
			<Parameter>
				<Name>Row2</Name>
				<Text> </Text>
				<TextId>1031</TextId>
				<Visible>RectHolesCnt > 0</Visible>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>RHoleWidthText</Name>
					<Value>Width</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>RHoleHeightText</Name>
					<Value>Height</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>RHoleUpText</Name>
					<Value>Hole up</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>RHoleAngleText</Name>
					<Value>Angle</Value>
					<ValueType>Text</ValueType>
				</Parameter>

        	</Parameter>
			<!--End table header-->

			<Parameter>
				<Name>RHolesData</Name>
				<Text>Holes Data</Text>
				<TextId>1032</TextId>
				<Value>[(0|0|0|0)] * 1</Value>
				<ValueType>tuple(Length, Length, Length, Angle)</ValueType>  <!-- mixed data table-->
				<Visible>RectHolesCnt > 0</Visible>
				<Dimensions>RectHolesCnt</Dimensions>
        	</Parameter>

		</Parameter>  <!-- End Rectangular holes expander-->

    </Page>

	<Page>
        <Name>PageReinforcement</Name>
        <Text>Reinforcement</Text>
        <TextId>1034</TextId>

		<Parameter>
			<Name>CreateReinf</Name>
			<Text>Create Reinforcement</Text>
			<TextId>1035</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>

		<Parameter>
			<Name>ConcrGrade</Name>
			<Text>Concrete grade</Text>
			<TextId>1036</TextId>
			<TextId>e_CONCRETE_GRADE</TextId>
			<Value>-1</Value>
			<ValueType>ReinfConcreteGrade</ValueType>
			<Visible>CreateReinf == True</Visible>
		</Parameter>

		<Parameter>
            <Name>ReinforcementMode</Name>
            <Text>Reinforcement mode</Text>
            <TextId>1037</TextId>
            <Value>0</Value>
			<Visible>CreateReinf == True</Visible>
            <ValueType>RadioButtonGroup</ValueType>

            <Parameter>
                <Name>RadioButton3</Name>
                <Text>Reinforcement bars</Text>
                <TextId>1038</TextId>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>

            <Parameter>
                <Name>RadioButton4</Name>
                <Text>Mesh</Text>
                <TextId>1039</TextId>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>
		</Parameter>







		<Parameter>
            <Name>MeshGroup</Name>
            <Text>Reinforcement mesh group</Text>
            <TextId>1040</TextId>
            <Value>-1</Value>
            <ValueType>ReinfMeshGroup</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
        </Parameter>


		<Parameter>
            <Name>ReinfMeshType1</Name>
            <Text>Reinforcement mesh type</Text>
            <TextId>1041</TextId>
            <Value>-1</Value>
            <ValueType>ReinfMeshType</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
        </Parameter>


		<Parameter>
			<Name>MeshBendingDir</Name>
			<Text>Mesh Bending Direction</Text>
			<TextId>1042</TextId>
			<Value>Longitudinal</Value>
			<ValueList>Longitudinal|Cross</ValueList>
			<ValueType>StringComboBox</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
		</Parameter>











		<Parameter>
			<Name>SteelGrade</Name>
			<Text>Reinforcement steel grade</Text>
			<TextId>1043</TextId>
			<Value>-1</Value>
			<ValueType>ReinfSteelGrade</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<Parameter>
            <Name>Expander10</Name>
            <Text>Cylinder reinforcement</Text>
            <TextId>1044</TextId>
            <Value>False</Value>
            <ValueType>Expander</ValueType>

			<!-- Bars data -->
				<Parameter>
                    <Name>dVer</Name>
                    <Text>Vertical bar diameter</Text>
                    <TextId>1045</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>

                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>
				<Parameter>
					<Name>StepVer</Name>
					<Text>Vertical bar distance</Text>
					<TextId>1046</TextId>
					<Value>101.6</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
                    <Name>dHor</Name>
                    <Text>Horizontal bar diameter</Text>
                    <TextId>1047</TextId>
                    <Value>12.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
				</Parameter>
				<Parameter>
					<Name>Overlap</Name>
					<Text>Overlapping length</Text>
					<TextId>1048</TextId>
					<Value>457.2</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>StepHor</Name>
					<Text>Horizontal bar distance</Text>
					<TextId>1049</TextId>
					<Value>101.6</Value>
					<ValueType>Length</ValueType>
				</Parameter>

				<!--Vertical bars Cover data -->
				<Parameter>
					<Name>Cover</Name>
					<Text>Interior side cover</Text>
					<TextId>1050</TextId>
					<Value>25.4</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>BarCoverStart</Name>
					<Text>Bar cover at start</Text>
					<TextId>1051</TextId>
					<Value>25.4</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>BarCoverEnd</Name>
					<Text>Bar cover at end</Text>
					<TextId>1052</TextId>
					<Value>25.4</Value>
					<ValueType>Length</ValueType>
				</Parameter>

				<!--Horizontal bars (rings) placement Cover data -->
				<Parameter>
					<Name>CoverBot</Name>
					<Text>Placement cover at bot</Text>
					<TextId>1053</TextId>
					<Value>50.8</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>CoverTop</Name>
					<Text>Placement cover at top</Text>
					<TextId>1054</TextId>
					<Value>50.8</Value>
					<ValueType>Length</ValueType>
				</Parameter>

		<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<Parameter>
            <Name>Expander11</Name>
            <Text>Foundation reinforcement</Text>
            <TextId>1055</TextId>
            <Value>False</Value>
            <ValueType>Expander</ValueType>

				<Parameter>
					<Name>dFoundation</Name>
					<Text>Bar diameter</Text>
					<TextId>1056</TextId>
					<Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>StepFoundation</Name>
					<Text>Bar distance</Text>
					<TextId>1057</TextId>
					<Value>101.6</Value>
					<ValueType>Length</ValueType>
				</Parameter>

				<Parameter>
					<Name>TorCoverFoundation</Name>
					<Text>Start/end bar cover</Text>
					<TextId>1058</TextId>
					<Value>25.4</Value>
					<ValueType>Length</ValueType>
				</Parameter>

				<Parameter>
					<Name>PlacementCover</Name>
					<Text>Cover for placement</Text>
					<TextId>1059</TextId>
					<Value>50.8</Value>
					<ValueType>Length</ValueType>
				</Parameter>

			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>


		<Parameter>
			<Name>Expander12</Name>
			<Text>Foundation mesh reinforcement</Text>
			<TextId>1060</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>


				<!--Parameter>
					<Name>FoundationMeshGroup1</Name>
					<Text>Foundation mesh group</Text>
					<TextId>1061</TextId>
					<Value></Value>
					<ValueType>ReinfMeshGroup</ValueType>
				</Parameter-->

				<Parameter>
					<Name>FoundationMeshType1</Name>
					<Text>Foundation mesh type</Text>
					<TextId>1062</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
       			</Parameter>

			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
		</Parameter>



		<Parameter>
            <Name>Expander13</Name>
            <Text>Holes</Text>
            <TextId>1063</TextId>
            <Value>False</Value>
			<Visible>CreateReinf == True</Visible>
            <ValueType>Expander</ValueType>
			<Parameter>
					<Name>HoleCover</Name>
					<Text>Holes cover</Text>
					<TextId>1064</TextId>
					<Value>25.4</Value>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>

	</Page>

	<Page>
        <Name>PageStyle</Name>
        <Text>Style</Text>
        <TextId>1065</TextId>
			<Parameter>
				<Name>Layer</Name>
				<Text>Layer</Text>
				<TextId>1066</TextId>
				<TextId>e_LAYER</TextId>
				<Value>-1</Value>
				<ValueType>Layer</ValueType>
			</Parameter>
			<Parameter>
				<Name>Pen</Name>
				<Text>Pen</Text>
				<TextId>1067</TextId>
				<TextId>e_PEN</TextId>
				<Value>1</Value>
				<ValueType>Pen</ValueType>
			</Parameter>
			<Parameter>
				<Name>PenByLayer</Name>
				<Text>Pen by layer</Text>
				<TextId>1068</TextId>
				<TextId>e_PEN_BY_LAYER</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>Stroke</Name>
				<Text>Linetype</Text>
				<TextId>1069</TextId>
				<TextId>e_LINETYPE</TextId>
				<Value>1</Value>
				<ValueType>Stroke</ValueType>
			</Parameter>
			<Parameter>
				<Name>StrokeByLayer</Name>
				<Text>Linetype by layer</Text>
				<TextId>1070</TextId>
				<TextId>e_LINETYPE_BY_LAYER</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>Color</Name>
				<Text>Color</Text>
				<TextId>1071</TextId>
				<TextId>e_COLOR</TextId>
				<Value>1</Value>
				<ValueType>Color</ValueType>
			</Parameter>
			<Parameter>
				<Name>ColorByLayer</Name>
				<Text>Color by layer</Text>
				<TextId>1072</TextId>
				<TextId>e_COLOR_BY_LAYER</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>UseGlobalProperties</Name>
				<Text>Use global settings for pen, linetype, color</Text>
				<TextId>1073</TextId>
				<TextId>1001</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>UseHelpConstruction</Name>
				<Text>Construction line</Text>
				<TextId>1074</TextId>
				<TextId>e_HELPCONSTRUCTION</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConvertToSolid</Name>
				<Text>Convert to solid</Text>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
            <Parameter>
                <Name>Approximation</Name>
                <Text>Approximation</Text>
                <Value>0.5</Value>
				<Visible>ConvertToSolid</Visible>
                <ValueType>Double</ValueType>
            </Parameter>
    </Page>

	<Page>
        <Name>PageViews</Name>
        <Text>Views</Text>
        <TextId>1075</TextId>
		<Parameter>
            <Name>Expander30</Name>
            <Text>Sections</Text>
            <TextId>1076</TextId>
            <Value>False</Value>
            <ValueType>Expander</ValueType>

			<Parameter>
				<Name>CreateViews</Name>
				<Text>Create sections</Text>
				<TextId>1077</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

            <Parameter>
                <Name>Row1</Name>
                <Text>View base point x/y</Text>
                <TextId>1078</TextId>
                <ValueType>Row</ValueType>
				<Visible>CreateViews == True</Visible>

                <Parameter>
                    <Name>ViewBasePnt</Name>
                    <Text>View base point x/y </Text>
                    <TextId>1079</TextId>
                    <Value>(2540,0)</Value>
                    <ValueType>Point2D</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
                <Name>Row2</Name>
                <Text>View offset vector</Text>
                <TextId>1080</TextId>
                <ValueType>Row</ValueType>
				<Visible>CreateViews == True</Visible>

                <Parameter>
                    <Name>ViewOffsetVec</Name>
                    <Text>View offset vector</Text>
                    <TextId>1080</TextId>
                    <Value>(0,508)</Value>
                    <ValueType>Vector2D</ValueType>
                </Parameter>
            </Parameter>

        </Parameter>


		<Parameter>
            <Name>Expander31</Name>
            <Text>Holes table</Text>
            <TextId>1081</TextId>
            <Value>False</Value>
            <ValueType>Expander</ValueType>

			<Parameter>
				<Name>CreateHolesTable</Name>
				<Text>Create table of holes</Text>
				<TextId>1082</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>TableBasePnt</Name>
				<Text> </Text>
				<TextId>1031</TextId>
				<Value>(2540,-1016)</Value>
				<ValueType>Point2D</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			 <!--_____________________________-->
			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			<Parameter>
				<Name>TableName</Name>
				<Text>Table name</Text>
				<TextId>1083</TextId>
				<Value>Holes list</Value>
				<Visible>CreateHolesTable == True</Visible>
				<ValueType>String</ValueType>
			</Parameter>

			<Parameter>
				<Name>TableNameFontHeight</Name>
				<Text>Table name font height</Text>
				<TextId>1084</TextId>
				<Value>6.35</Value>
				<MinValue>0</MinValue>>
				<ValueType>Length</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			 <!--_____________________________-->
			<Parameter>
				<Name>Separator2</Name>
				<ValueType>Separator</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			<Parameter>
				<Name>TableHeaderHeight</Name>
				<Text>Table header height</Text>
				<TextId>1085</TextId>
				<Value>12.7</Value>
				<MinValue>0</MinValue>>
				<ValueType>Length</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			<Parameter>
				<Name>TableHeaderFontHeight</Name>
				<Text>Header font height</Text>
				<TextId>1086</TextId>
				<Value>12.7</Value>
				<MinValue>0</MinValue>>
				<ValueType>Length</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			<Parameter>
                <Name>Row2</Name>
                <Text>Column names</Text>
                <TextId>1087</TextId>
                <ValueType>Row</ValueType>
				<Visible>CreateHolesTable == True</Visible>

				<Parameter>
					<Name>ColumnNames</Name>
					<Text>Column names</Text>
					<TextId>1087</TextId>
					<Value>[(Type|Size|Hole Up|Orientation)] * 1</Value>
					<ValueType>tuple(String, String, String, String)</ValueType>  <!-- mixed data table-->
					<Dimensions>1</Dimensions>
				</Parameter>
			</Parameter>

			<Parameter>
                <Name>Row3</Name>
                <Text>Column sizes</Text>
                <TextId>1088</TextId>
                <ValueType>Row</ValueType>
				<Visible>CreateHolesTable == True</Visible>

				<Parameter>
					<Name>ColumnSizes</Name>
					<Text>Column sizes</Text>
					<TextId>1088</TextId>
					<Value>[(25.4|25.4|25.4|38.1)] * 1</Value>
					<ValueType>tuple(Length, Length, Length, Length)</ValueType>  <!-- mixed data table-->
					<Dimensions>1</Dimensions>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>RowHeight</Name>
				<Text>Row height</Text>
				<TextId>1089</TextId>
				<Value>12.7</Value>
				<MinValue>0</MinValue>>
				<ValueType>Length</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			<Parameter>
				<Name>TableRowFontHeight</Name>
				<Text>Row font height</Text>
				<TextId>1090</TextId>
				<Value>6.35</Value>
				<MinValue>0</MinValue>>
				<ValueType>Length</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>

			 <!--_____________________________-->
			<Parameter>
				<Name>Separator3</Name>
				<ValueType>Separator</ValueType>
				<Visible>CreateHolesTable == True</Visible>
			</Parameter>
			<!--Table header-->
			<Parameter>
				<Name>Row2</Name>
				<Text> </Text>
				<TextId>1031</TextId>
				<Visible>CreateHolesTable == True</Visible>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>PaddingLeftText</Name>
					<Value>Left</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>PaddingRightText</Name>
					<Value>Right</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>PaddingBottomText</Name>
					<Value>Top</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>PaddingTopText</Name>
					<Value>Bottom</Value>
					<ValueType>Text</ValueType>
				</Parameter>

        	</Parameter>
			<!--End table header-->

			<Parameter>
                <Name>Row4</Name>
                <Text>Padding</Text>
                <TextId>1091</TextId>
                <ValueType>Row</ValueType>
				<Visible>CreateHolesTable == True</Visible>

				<Parameter>
					<Name>Padding</Name>
					<Text>Padding</Text>
					<TextId>1091</TextId>
					<Value>[(1.016|1.016|1.016|1.016)] * 1</Value>
					<ValueType>tuple(Length, Length, Length, Length)</ValueType>  <!-- mixed data table-->
					<Dimensions>1</Dimensions>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>VerticalAlignment</Name>
				<Text>Vertical alignment</Text>
				<TextId>1092</TextId>
				<Value>Bottom</Value>
				<ValueList>Bottom|Middle|Top</ValueList>
				<Visible>CreateHolesTable == True</Visible>
				<ValueType>StringComboBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>HorizontalAlignment</Name>
				<Text>Horizontal alignment</Text>
				<TextId>1093</TextId>
				<Value>Left</Value>
				<ValueList>Left|Middle|Right</ValueList>
				<Visible>CreateHolesTable == True</Visible>
				<ValueType>StringComboBox</ValueType>
			</Parameter>

		</Parameter>

    </Page>

</Element>
