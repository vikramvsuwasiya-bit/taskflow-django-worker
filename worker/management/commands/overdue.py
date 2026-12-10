import os
import time
from django.core.management.base import BaseCommand
from django.db import connection, close_old_connections, OperationalError, ProgrammingError
from django.utils import timezone

class Command(BaseCommand):
    help = 'Mark unfinished tasks past their due date as overdue.'

    def add_arguments(self, parser):
        parser.add_argument('--watch', action='store_true')

    def handle(self, *args, **options):
        while True:
            try:
                close_old_connections()
                with connection.cursor() as cursor:
                    cursor.execute("UPDATE tasks SET status = %s, updated_at = %s WHERE due_date < %s AND status IN (%s, %s)", ['OVERDUE', timezone.now().replace(tzinfo=None), timezone.now().date(), 'TODO', 'IN_PROGRESS'])
                    self.stdout.write(f'{cursor.rowcount} tasks marked overdue')
            except (OperationalError, ProgrammingError) as exc:
                if not options['watch']:
                    raise
                self.stderr.write(str(exc))
            if not options['watch']:
                break
            time.sleep(max(5, int(os.getenv('CHECK_INTERVAL', '30'))))
