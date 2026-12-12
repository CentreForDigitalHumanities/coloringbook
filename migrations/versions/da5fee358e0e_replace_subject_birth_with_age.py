"""
Replace Subject.birth with age_year and age_month on SurveySubject

The age fields live on the SurveySubject association, because a subject can
theoretically participate in multiple surveys. The field is nullable because
existing data cannot be migrated. (This is confirmed with the researchers.)

NB: when migrating back, the data in the age fields will be lost. Make sure to
back up the database if these must be preserved.

This migration also replaces the StartingForm birth_label and
birth_placeholder columns with age_year/age_month labels and
placeholders. Existing StartingForm records get Dutch default labels.

Revision ID: da5fee358e0e
Revises: f94547b88580
Create Date: 2026-12-11 12:49:00.000000

"""

# revision identifiers, used by Alembic.
revision = "da5fee358e0e"
down_revision = "f94547b88580"

from alembic import op
import sqlalchemy as sa


def upgrade():
    with op.batch_alter_table("subject") as batch_op:
        batch_op.drop_column("birth")

    with op.batch_alter_table("survey_subject") as batch_op:
        batch_op.add_column(sa.Column("age_year", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("age_month", sa.Integer(), nullable=True))

    with op.batch_alter_table("starting_form") as batch_op:
        batch_op.add_column(
            sa.Column(
                "age_year_label",
                sa.String(30),
                nullable=False,
                server_default="Leeftijd (jaren)",
            )
        )
        batch_op.add_column(
            sa.Column(
                "age_year_placeholder",
                sa.String(10),
                nullable=False,
                server_default="yy",
            )
        )
        batch_op.add_column(
            sa.Column(
                "age_month_label",
                sa.String(30),
                nullable=False,
                server_default="Leeftijd (maanden)",
            )
        )
        batch_op.add_column(
            sa.Column(
                "age_month_placeholder",
                sa.String(10),
                nullable=False,
                server_default="mm",
            )
        )
        batch_op.drop_column("birth_label")
        batch_op.drop_column("birth_placeholder")


def downgrade():
    with op.batch_alter_table("subject") as batch_op:
        batch_op.add_column(sa.Column("birth", sa.DateTime(), nullable=True))
    with op.batch_alter_table("survey_subject") as batch_op:
        batch_op.drop_column("age_year")
        batch_op.drop_column("age_month")
    with op.batch_alter_table("starting_form") as batch_op:
        batch_op.add_column(sa.Column("birth_label", sa.String(30), nullable=True))
        batch_op.add_column(
            sa.Column("birth_placeholder", sa.String(10), nullable=True)
        )
        batch_op.drop_column("age_year_label")
        batch_op.drop_column("age_year_placeholder")
        batch_op.drop_column("age_month_label")
        batch_op.drop_column("age_month_placeholder")
